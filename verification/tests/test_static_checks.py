"""Executable fixtures and hostile mutation checks for static verification scripts."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
SCRIPTS = ROOT / "scripts"
FIXTURES = Path(__file__).resolve().parent / "fixtures"


def run(script: str, *args: str) -> tuple[int, dict]:
    completed = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(SCRIPTS / script), *args],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return completed.returncode, json.loads(completed.stdout)


def copy_repo_surface(destination: Path) -> None:
    for rel in [
        "README.md",
        "START-HERE.md",
        "HOST-MATRIX.md",
        "CHANGELOG.md",
        "SUPPORT.md",
        "SECURITY.md",
        "DATA-AND-PRIVACY.md",
        "TERMS-OF-USE.md",
        "LICENSE.md",
        "ATTRIBUTION.md",
        "NOTICE.md",
        "TRADEMARKS.md",
        "documentation-manifest.json",
    ]:
        shutil.copy2(REPO / rel, destination / rel)
    shutil.copytree(REPO / "docs", destination / "docs")
    shutil.copytree(REPO / ".agents", destination / ".agents")
    shutil.copytree(REPO / "plugins", destination / "plugins")
    shutil.copytree(REPO / "dist", destination / "dist")
    (destination / "verification" / "evals").mkdir(parents=True, exist_ok=True)
    for f in (REPO / "verification" / "evals").glob("*"):
        if f.is_file():
            shutil.copy2(f, destination / "verification" / "evals" / f.name)
    shutil.copy2(
        REPO / "verification" / "source-custody.json",
        destination / "verification" / "source-custody.json",
    )


class StaticCheckFixtures(unittest.TestCase):
    def test_current_repo_passes_all_static_gates(self) -> None:
        code, result = run("check_content_boundaries.py", "--repo", str(REPO))
        self.assertEqual(code, 0, result)

        code, result = run(
            "check_distribution_topology.py",
            "--repo",
            str(REPO),
            "--claude-root",
            str(REPO / "dist" / "claude-code" / "impactful-tom"),
            "--require-claude",
        )
        self.assertEqual(code, 0, result)

        code, result = run("check_release_exclusions.py", "--repo", str(REPO))
        self.assertEqual(code, 0, result)

        code, result = run("check_documentation_site.py", "--repo", str(REPO))
        self.assertEqual(code, 0, result)

    def test_distribution_topology_rejects_version_drift(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            candidate = Path(temp) / "repo"
            candidate.mkdir()
            copy_repo_surface(candidate)
            manifest_path = candidate / "dist/claude-code/impactful-tom/package-manifest.yaml"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["version"] = "1.9.9"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            code, result = run(
                "check_distribution_topology.py",
                "--repo",
                str(candidate),
                "--claude-root",
                str(candidate / "dist/claude-code/impactful-tom"),
                "--require-claude",
            )
            self.assertEqual(code, 1, result)
            self.assertTrue(any("must match plugin version" in e for e in result["errors"]))

    def test_distribution_topology_rejects_evals_bundled_in_runtime(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            candidate = Path(temp) / "repo"
            candidate.mkdir()
            copy_repo_surface(candidate)
            leaked = candidate / "plugins/impactful-tom/skills/impactful-tom/evals/leaked.yaml"
            leaked.parent.mkdir(parents=True, exist_ok=True)
            leaked.write_text("{}", encoding="utf-8")
            code, result = run(
                "check_distribution_topology.py",
                "--repo",
                str(candidate),
                "--claude-root",
                str(candidate / "dist/claude-code/impactful-tom"),
                "--require-claude",
            )
            self.assertEqual(code, 1, result)
            self.assertTrue(any("must not bundle maintainer evals/" in e for e in result["errors"]))

    def test_release_exclusions_reject_private_filename(self) -> None:
        code, result = run("check_release_exclusions.py", "--repo", str(FIXTURES / "leak-repo"))
        self.assertEqual(code, 1, result)
        self.assertTrue(any("release-excluded source filename" in item for item in result["errors"]))

    def test_content_gate_rejects_warning_label_and_impersonation(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            candidate = Path(temp) / "repo"
            candidate.mkdir()
            copy_repo_surface(candidate)
            skill = candidate / "plugins/impactful-tom/skills/impactful-tom/SKILL.md"
            skill.write_text(
                skill.read_text(encoding="utf-8")
                + "\nYou are Tom Bilyeu.\nThis is unofficial fair use.\n",
                encoding="utf-8",
            )
            code, result = run("check_content_boundaries.py", "--repo", str(candidate))
            self.assertEqual(code, 1, result)
            self.assertTrue(any("deceptive literal identity" in item for item in result["errors"]))
            self.assertTrue(any("warning-label status" in item for item in result["errors"]))

    def test_documentation_gate_rejects_low_contrast_in_live_css(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            candidate = Path(temp) / "repo"
            candidate.mkdir()
            copy_repo_surface(candidate)
            css_path = candidate / "docs/assets/css/site.css"
            # Sabotage light ink to very low contrast against #f4efe9 canvas
            css_path.write_text(
                css_path.read_text(encoding="utf-8").replace("--ink: #181311;", "--ink: #d9d0c8;", 1),
                encoding="utf-8",
            )
            code, result = run("check_documentation_site.py", "--repo", str(candidate))
            self.assertEqual(code, 1, result)
            self.assertTrue(
                any("live site.css light body ink on canvas contrast" in item for item in result["errors"]),
                result,
            )

    def test_documentation_gate_tracks_manifest_version_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            candidate = Path(temp) / "repo"
            candidate.mkdir()
            copy_repo_surface(candidate)
            manifest_path = candidate / "documentation-manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["product"]["version"] = "2.9.9"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            code, result = run("check_documentation_site.py", "--repo", str(candidate))
            self.assertEqual(code, 1, result)
            self.assertTrue(
                any("releases/tag/v2.9.9" in item for item in result["errors"]),
                result,
            )


if __name__ == "__main__":
    unittest.main()
