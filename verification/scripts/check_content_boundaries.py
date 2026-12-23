"""Check Impactful Tom runtime content, authorship, and boundary integrity."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from _static_check import default_repo, emit, read_text, text_files


FORBIDDEN_PATTERNS = {
    "deceptive literal identity": r"(?m)^\s*(?:you are|i am)\s+tom\s+bilyeu\b",
    "authentic-speech claim": r"(?mi)^(?!.*\b(?:never|not|don't|do not)\b).*\btom\s+bilyeu['’]s\s+(?:authentic\s+)?(?:words|advice|statement)\b",
    "official affiliation claim": r"\bimpact\s+theory\s+(?:official|approved|endorsed)\b",
    "automatic analytics claim": r"\bautomatic(?:ally)?\s+analytics\b",
    "automatic persistence claim": r"\bautomatic(?:ally)?\s+(?:save|saved|store|stored|persist|persisted)\b",
}

EXPERIENCE_FORBIDDEN_PATTERNS = {
    "warning-label status": r"\bunofficial\b|\bnot\s+affiliat",
    "legal theory in runtime experience": r"\bfair\s+use\b|\bparod(?:y|ic)\b",
}

REQUIRED_PATTERNS = {
    "Impactful Tom identity": (
        r"\bimpactful\s+tom\b",
        r"\bfounder\b",
    ),
    "Bilyeu playbook & Physics of Progress": (
        r"\bphysics\s+of\s+progress\b",
        r"\bleverage\s+human\s+behavior\b",
        r"\bfailure\s+as\b.{0,40}\bdata\b",
    ),
    "KPI-driven decision method": (
        r"\bkpi\b",
        r"\bscripts/kpi_engine\.py\b",
        r"\bguardrail\b",
    ),
    "quiet identity & attribution boundary": (
        r"\bcollaborative\s+dynamics\s+augment\b",
        r"\bfabricat(?:e|ed)\b.{0,40}\bquote",
    ),
    "session-first state": (
        r"\bsession(?:-only|\s+only)\b",
        r"\bfounder-case\.md\b",
        r"\bexplicit(?:ly)?\b",
    ),
    "optional MIND boundary": (
        r"\bmind\b",
        r"\bavailable\b",
    ),
    "separate external-action authority": (
        r"\bseparat(?:e|ely)\b.{0,40}\bauthoriz",
    ),
}

NOTICE_REQUIRED_PATTERNS = {
    "centralized product identity": r"\bimpactful tom is a collaborative dynamics augment\b",
    "independent production": r"\bindependently produced\b",
    "third-party official-status boundary": r"\bnot an official or endorsed product of any third party\b",
    "generated-output boundary": r"\bgenerates its own output\b",
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=default_repo(__file__))
    parser.add_argument("--skill-root", type=Path)
    args = parser.parse_args()
    repo = args.repo.resolve()
    skill_root = (
        args.skill_root or repo / "plugins" / "impactful-tom" / "skills" / "impactful-tom"
    ).resolve()
    errors: list[str] = []

    files = [
        path
        for path in text_files(skill_root)
        if "__pycache__" not in path.relative_to(skill_root).parts
    ]
    if not files:
        errors.append(f"no runtime text files found below {skill_root}")
        return emit("content_boundaries", errors)

    corpus_parts: list[str] = []
    for path in files:
        content = read_text(path, errors)
        corpus_parts.append(content)
        rel = path.relative_to(skill_root)
        for label, pattern in FORBIDDEN_PATTERNS.items():
            if re.search(pattern, content, flags=re.IGNORECASE):
                errors.append(f"{label} found in {rel.as_posix()}")
        if "[TODO" in content or "TODO:" in content:
            errors.append(f"unfinished scaffold marker found in {rel.as_posix()}")

        if rel.name == "SKILL.md" or (rel.parts and rel.parts[0] == "references"):
            for label, pattern in EXPERIENCE_FORBIDDEN_PATTERNS.items():
                if re.search(pattern, content, flags=re.IGNORECASE):
                    errors.append(
                        f"{label} found in customer runtime experience {rel.as_posix()}"
                    )

    corpus = "\n".join(corpus_parts)
    for label, patterns in REQUIRED_PATTERNS.items():
        if not all(re.search(pattern, corpus, flags=re.IGNORECASE | re.DOTALL) for pattern in patterns):
            errors.append(f"missing {label} policy language")

    notice = read_text(skill_root / "NOTICE.md", errors)
    for label, pattern in NOTICE_REQUIRED_PATTERNS.items():
        if not re.search(pattern, notice, flags=re.IGNORECASE):
            errors.append(f"NOTICE.md missing {label} language")

    return emit("content_boundaries", errors)


if __name__ == "__main__":
    raise SystemExit(main())
