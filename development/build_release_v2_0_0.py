"""Build frozen Impactful Tom v2.0.0 release stage and compressed deterministic archives."""

from __future__ import annotations

import hashlib
import json
import shutil
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VERSION = "2.0.0"
STAGE = ROOT / "release" / "stage" / f"impactful-tom-v{VERSION}"
ASSETS = ROOT / "release" / "assets" / f"v{VERSION}"
FIXED_TIME = (2026, 12, 22, 12, 0, 0)
MAX_MEMBER_LEN = 120


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def records(root: Path, *, exclude_manifest: bool = False) -> list[dict[str, object]]:
    items: list[dict[str, object]] = []
    for path in sorted(
        (item for item in root.rglob("*") if item.is_file() and "__pycache__" not in item.parts),
        key=lambda item: item.relative_to(root).as_posix(),
    ):
        relative = path.relative_to(root).as_posix()
        if exclude_manifest and relative == "RELEASE-MANIFEST.json":
            continue
        items.append({"path": relative, "bytes": path.stat().st_size, "sha256": sha256(path)})
    return items


def tree_digest(items: list[dict[str, object]]) -> str:
    digest = hashlib.sha256()
    for item in items:
        digest.update(str(item["path"]).encode("utf-8"))
        digest.update(b"\0")
        digest.update(bytes.fromhex(str(item["sha256"])))
    return digest.hexdigest()


def write_zip(source: Path, destination: Path, top_level: str) -> None:
    seen_folded: set[str] = set()
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(
            (item for item in source.rglob("*") if item.is_file() and "__pycache__" not in item.parts),
            key=lambda item: item.relative_to(source).as_posix(),
        ):
            relative = path.relative_to(source).as_posix()
            member = f"{top_level}/{relative}"
            if len(member) > MAX_MEMBER_LEN:
                raise ValueError(f"ZIP member exceeds {MAX_MEMBER_LEN} chars ({len(member)}): {member}")
            folded = member.casefold()
            if folded in seen_folded:
                raise ValueError(f"Case-folding ZIP path collision: {member}")
            seen_folded.add(folded)
            info = zipfile.ZipInfo(member, FIXED_TIME)
            info.create_system = 3
            info.compress_type = zipfile.ZIP_DEFLATED
            info.flag_bits |= 0x800  # UTF-8 filename encoding
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())


def main() -> int:
    replace_generated = sys.argv[1:] == ["--replace-generated"]
    if sys.argv[1:] and not replace_generated:
        raise SystemExit("usage: build_release_v2_0_0.py [--replace-generated]")

    existing = [path for path in [STAGE, ASSETS] if path.exists()]
    if existing and not replace_generated:
        raise SystemExit("refusing to overwrite an existing 2.0.0 stage or asset directory")
    for path in existing:
        resolved = path.resolve()
        expected_parent = (ROOT / "release").resolve()
        if resolved == expected_parent or expected_parent not in resolved.parents:
            raise SystemExit(f"refusing generated cleanup outside release root: {resolved}")
        shutil.rmtree(resolved)

    STAGE.mkdir(parents=True)
    ASSETS.mkdir(parents=True)

    # First build the single-root Claude/Antigravity/generic skill ZIP
    claude_zip = ASSETS / f"impactful-tom-v{VERSION}-claude-code-generic-skill.zip"
    write_zip(ROOT / "dist" / "claude-code" / "impactful-tom", claude_zip, "impactful-tom")

    # Populate lean complete customer kit stage (no Jekyll PNG bloat, no duplicate unpacked Claude copy)
    shutil.copytree(ROOT / ".agents", STAGE / ".agents")
    shutil.copytree(
        ROOT / "plugins",
        STAGE / "plugins",
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )
    (STAGE / "dist" / "claude-code").mkdir(parents=True, exist_ok=True)
    shutil.copy2(claude_zip, STAGE / "dist" / "claude-code" / "impactful-tom.zip")

    for filename in [
        "START-HERE.md",
        "HOST-MATRIX.md",
        "README.md",
        "CHANGELOG.md",
        "ATTRIBUTION.md",
        "DATA-AND-PRIVACY.md",
        "LICENSE.md",
        "NOTICE.md",
        "SECURITY.md",
        "SUPPORT.md",
        "TERMS-OF-USE.md",
        "TRADEMARKS.md",
    ]:
        shutil.copy2(ROOT / filename, STAGE / filename)

    stage_records = records(STAGE, exclude_manifest=True)
    manifest = {
        "format": "cd-augment-release-manifest/v1",
        "product": "Impactful Tom",
        "version": VERSION,
        "manifest_scope": "All customer kit files except RELEASE-MANIFEST.json itself",
        "file_count": len(stage_records),
        "tree_sha256": tree_digest(stage_records),
        "files": stage_records,
    }
    (STAGE / "RELEASE-MANIFEST.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    archive_specs = [
        (STAGE, ASSETS / f"impactful-tom-v{VERSION}.zip", f"impactful-tom-v{VERSION}"),
        (
            ROOT / "plugins" / "impactful-tom",
            ASSETS / f"impactful-tom-v{VERSION}-codex-plugin.zip",
            "impactful-tom",
        ),
        (
            ROOT / "plugins" / "impactful-tom" / "skills" / "impactful-tom",
            ASSETS / f"impactful-tom-v{VERSION}-standalone-skill.zip",
            "impactful-tom",
        ),
    ]
    for source, destination, top_level in archive_specs:
        write_zip(source, destination, top_level)

    all_assets = sorted([claude_zip, *(dest for _, dest, _ in archive_specs)], key=lambda p: p.name)
    checksum_lines = [f"{sha256(dest)}  {dest.name}" for dest in all_assets]
    (ASSETS / "SHA256SUMS.txt").write_text(
        "\n".join(checksum_lines) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(
        json.dumps(
            {
                "version": VERSION,
                "stage_files": len(stage_records),
                "assets": {a.name: a.stat().st_size for a in all_assets},
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
