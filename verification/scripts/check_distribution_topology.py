"""Validate Codex plugin closure, script closure, and portable Claude/generic skill parity."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from _static_check import default_repo, emit, read_json, read_text, relative, text_files


SKILL_NAME = "impactful-tom"
RESOURCE_PATTERN = re.compile(
    r"(?<![\w.-])((?:references|assets|scripts)/[A-Za-z0-9][A-Za-z0-9._/-]*)"
)
SEMVER_PATTERN = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$"
)


def parse_frontmatter(skill_path: Path, errors: list[str]) -> dict[str, str]:
    content = read_text(skill_path, errors)
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        errors.append(f"SKILL.md lacks opening YAML frontmatter: {skill_path}")
        return {}
    try:
        end = next(index for index, line in enumerate(lines[1:], 1) if line.strip() == "---")
    except StopIteration:
        errors.append(f"SKILL.md lacks closing YAML frontmatter: {skill_path}")
        return {}
    values: dict[str, str] = {}
    for line in lines[1:end]:
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip("\"'")
    if values.get("name") != SKILL_NAME:
        errors.append(f"SKILL frontmatter name must be '{SKILL_NAME}'")
    description = values.get("description", "")
    if not description or "TODO" in description.upper():
        errors.append("SKILL frontmatter description is missing or unfinished")
    return values


def validate_resources(skill_root: Path, errors: list[str]) -> None:
    for path in text_files(skill_root):
        if "__pycache__" in path.relative_to(skill_root).parts:
            continue
        content = read_text(path, errors)
        for raw_path in RESOURCE_PATTERN.findall(content):
            candidate = (skill_root / raw_path).resolve()
            try:
                candidate.relative_to(skill_root.resolve())
            except ValueError:
                errors.append(
                    f"reference escapes skill root in {relative(path, skill_root)}: {raw_path}"
                )
                continue
            if not candidate.exists():
                errors.append(
                    f"missing runtime resource in {relative(path, skill_root)}: {raw_path}"
                )


def validate_openai_yaml(path: Path, expected_description: str, errors: list[str]) -> None:
    content = read_text(path, errors)
    for key in ("display_name", "short_description", "default_prompt"):
        if not re.search(rf"^\s*{key}:\s*['\"].+['\"]\s*$", content, flags=re.MULTILINE):
            errors.append(f"agents/openai.yaml lacks a quoted {key}")
    if "$impactful-tom" not in content:
        errors.append("agents/openai.yaml default prompt does not invoke $impactful-tom")
    match = re.search(r"^\s*short_description:\s*['\"](.+)['\"]\s*$", content, flags=re.MULTILINE)
    if match and expected_description and match.group(1) != expected_description:
        errors.append("agents/openai.yaml short_description must match SKILL.md description")


def portable_files(root: Path) -> dict[str, bytes]:
    files: dict[str, bytes] = {}
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if path.is_file() and "agents" not in rel.parts and "__pycache__" not in rel.parts:
            files[rel.as_posix()] = path.read_bytes()
    return files


def validate_claude_copy(canonical: Path, claude_root: Path, errors: list[str]) -> None:
    if not claude_root.is_dir():
        errors.append(f"Claude/generic skill root is missing: {claude_root}")
        return
    if not (claude_root / "SKILL.md").is_file():
        errors.append(f"Claude/generic skill lacks SKILL.md: {claude_root}")
        return
    if (claude_root / "evals").exists():
        errors.append("Claude/generic runtime skill directory must not bundle maintainer evals/")
    expected = portable_files(canonical)
    actual = portable_files(claude_root)
    missing = sorted(set(expected) - set(actual))
    extra = sorted(set(actual) - set(expected))
    changed = sorted(name for name in set(expected) & set(actual) if expected[name] != actual[name])
    if missing:
        errors.append(f"Claude/generic skill is missing canonical files: {', '.join(missing)}")
    if extra:
        errors.append(f"Claude/generic skill has unexpected files: {', '.join(extra)}")
    if changed:
        errors.append(f"Claude/generic skill differs from canonical files: {', '.join(changed)}")


def validate_versioned_manifest(
    path: Path, version_key: str, label: str, expected_version: str, errors: list[str]
) -> None:
    manifest = read_json(path, errors, label)
    if manifest.get(version_key) != expected_version:
        errors.append(f"{label} {version_key} must match plugin version {expected_version}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=default_repo(__file__))
    parser.add_argument("--claude-root", type=Path)
    parser.add_argument("--require-claude", action="store_true")
    args = parser.parse_args()
    repo = args.repo.resolve()
    errors: list[str] = []
    warnings: list[str] = []

    marketplace = read_json(
        repo / ".agents" / "plugins" / "marketplace.json", errors, "marketplace manifest"
    )
    entries = (
        marketplace.get("plugins", []) if isinstance(marketplace.get("plugins", []), list) else []
    )
    entry = next(
        (item for item in entries if isinstance(item, dict) and item.get("name") == SKILL_NAME),
        None,
    )
    if entry is None:
        errors.append("marketplace manifest lacks impactful-tom plugin entry")
    else:
        source = entry.get("source", {})
        if not isinstance(source, dict) or source.get("path") != "./plugins/impactful-tom":
            errors.append("marketplace source path must be ./plugins/impactful-tom")
        policy = entry.get("policy", {})
        if not isinstance(policy, dict) or policy.get("installation") != "AVAILABLE":
            errors.append("marketplace policy must expose installation AVAILABLE")

    plugin_root = repo / "plugins" / SKILL_NAME
    plugin = read_json(plugin_root / ".codex-plugin" / "plugin.json", errors, "plugin manifest")
    if plugin.get("name") != SKILL_NAME:
        errors.append("plugin manifest name must be impactful-tom")
    plugin_version = plugin.get("version")
    if not isinstance(plugin_version, str) or not SEMVER_PATTERN.fullmatch(plugin_version):
        errors.append("plugin manifest version must be a SemVer string")
        plugin_version = "<invalid>"
    if plugin.get("skills") != "./skills/":
        errors.append("plugin manifest skills path must be ./skills/")

    skill_root = plugin_root / "skills" / SKILL_NAME
    skill_path = skill_root / "SKILL.md"
    fm: dict[str, str] = {}
    if not skill_path.is_file():
        errors.append(f"missing canonical SKILL.md: {skill_path}")
    else:
        fm = parse_frontmatter(skill_path, errors)
        validate_resources(skill_root, errors)

    if (skill_root / "evals").exists():
        errors.append(
            "canonical runtime skill directory must not bundle maintainer evals/ (keep in verification/evals/)"
        )

    openai_yaml = skill_root / "agents" / "openai.yaml"
    if not openai_yaml.is_file():
        errors.append(f"missing Codex interface file: {openai_yaml}")
    else:
        validate_openai_yaml(openai_yaml, fm.get("description", ""), errors)

    plugin_short = plugin.get("interface", {}).get("shortDescription", "")
    if fm.get("description") and plugin_short != fm["description"]:
        errors.append("plugin.json interface.shortDescription must match SKILL.md description")

    for directory in ("references", "assets", "scripts"):
        path = skill_root / directory
        if not path.is_dir() or not any(path.iterdir()):
            errors.append(f"required runtime directory is missing or empty: {path}")

    if not (skill_root / "scripts" / "kpi_engine.py").is_file():
        errors.append("missing deterministic KPI engine script: scripts/kpi_engine.py")

    validate_versioned_manifest(
        skill_root / "package-manifest.yaml",
        "version",
        "canonical package manifest",
        plugin_version,
        errors,
    )

    eval_manifest = repo / "verification" / "evals" / "eval-manifest.yaml"
    if eval_manifest.is_file():
        validate_versioned_manifest(
            eval_manifest,
            "package_version",
            "verification eval manifest",
            plugin_version,
            errors,
        )

    if args.claude_root:
        claude_root = args.claude_root.resolve()
        validate_claude_copy(skill_root, claude_root, errors)
        validate_versioned_manifest(
            claude_root / "package-manifest.yaml",
            "version",
            "Claude/generic package manifest",
            plugin_version,
            errors,
        )
    elif args.require_claude:
        errors.append("--require-claude needs an explicit --claude-root")
    else:
        warnings.append(
            "Claude/generic distribution not checked; rerun with --claude-root and --require-claude"
        )
    return emit("distribution_topology", errors, warnings)


if __name__ == "__main__":
    raise SystemExit(main())
