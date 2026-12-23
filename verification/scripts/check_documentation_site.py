"""Dependency-free verification for the public Impactful Tom documentation site."""

from __future__ import annotations

import argparse
import json
import re
import struct
from pathlib import Path
from urllib.parse import urlsplit

from _static_check import emit, read_text, relative


EXPECTED_ORIGIN = "https://stunspot.github.io"
EXPECTED_BASEURL = "/impactful-tom"

REQUIRED_TEXT_FILES = [
    "README.md",
    "START-HERE.md",
    "HOST-MATRIX.md",
    "docs/_config.yml",
    "docs/_layouts/default.html",
    "docs/assets/css/site.css",
    "docs/index.md",
    "docs/404.html",
    "docs/getting-started.md",
    "docs/installing-and-maintaining.md",
    "docs/privacy-and-boundaries.md",
    "docs/provenance-and-verification.md",
    "docs/troubleshooting.md",
    "docs/site.webmanifest",
    "documentation-manifest.json",
    "NOTICE.md",
    "LICENSE.md",
    "CHANGELOG.md",
]

PAGE_FILES = [
    "docs/index.md",
    "docs/getting-started.md",
    "docs/installing-and-maintaining.md",
    "docs/privacy-and-boundaries.md",
    "docs/provenance-and-verification.md",
    "docs/troubleshooting.md",
    "docs/404.html",
]

IMAGE_CONTRACTS = {
    "docs/assets/images/impactful-tom-header.png": (2060, 763, 3_000_000),
    "docs/assets/images/impactful-tom-social-card.jpg": (1731, 909, 3_000_000),
    "docs/assets/images/impactful-tom-pages-hero.png": (1536, 1024, 4_000_000),
    "docs/assets/images/impactful-tom-mark-512.png": (512, 512, 500_000),
    "docs/assets/images/impactful-tom-mark-192.png": (192, 192, 150_000),
    "docs/assets/images/apple-touch-icon.png": (180, 180, 150_000),
    "docs/assets/images/favicon-48.png": (48, 48, 25_000),
    "docs/assets/images/favicon-32.png": (32, 32, 25_000),
    "docs/assets/images/favicon-16.png": (16, 16, 10_000),
}

STALE_PATTERNS = {
    "prepared for publication": re.compile(r"\bprepared for publication\b", re.I),
    "no public GitHub repository": re.compile(r"\bno public GitHub repository\b", re.I),
    "not yet public": re.compile(r"\bnot yet public\b", re.I),
    "external checksum install blocker": re.compile(
        r"\bif the page is absent or the checksums do not match,\s*stop\b", re.I
    ),
}

LIQUID_URL = re.compile(
    r"""\{\{\s*["'](?P<path>[^"']+)["']\s*\|\s*(?P<filter>relative_url|absolute_url)\s*\}\}"""
)
MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\((?P<target>[^)\n]+)\)")
HTML_LINK = re.compile(r"""(?:href|src)=(?P<quote>["'])(?P<target>.*?)(?P=quote)""", re.I)


def parse_simple_yaml(text: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for raw_line in text.splitlines():
        if not raw_line or raw_line[0].isspace() or raw_line.lstrip().startswith("#"):
            continue
        if ":" not in raw_line:
            continue
        key, value = raw_line.split(":", 1)
        key = key.strip()
        value = value.strip().strip("\"'")
        if key:
            values[key] = value
    return values


def expected_release_version(repo: Path, errors: list[str]) -> str:
    manifest_path = repo / "documentation-manifest.json"
    try:
        manifest = json.loads(read_text(manifest_path, errors))
    except (json.JSONDecodeError, OSError) as exc:
        errors.append(f"invalid documentation manifest: {exc}")
        return "<invalid>"
    product = manifest.get("product", {})
    version = product.get("version") if isinstance(product, dict) else None
    if not isinstance(version, str) or not re.fullmatch(
        r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?", version
    ):
        errors.append("documentation manifest product.version must be a SemVer string")
        return "<invalid>"
    return version


def parse_front_matter(path: Path, errors: list[str]) -> tuple[dict[str, str], str]:
    text = read_text(path, errors)
    lines = text.splitlines()
    label = path.as_posix()
    if not lines or lines[0].strip() != "---":
        errors.append(f"missing front matter: {label}")
        return {}, text
    try:
        end = next(index for index, line in enumerate(lines[1:], start=1) if line.strip() == "---")
    except StopIteration:
        errors.append(f"unterminated front matter: {label}")
        return {}, text
    return parse_simple_yaml("\n".join(lines[1:end])), "\n".join(lines[end + 1 :])


def image_dimensions(path: Path, errors: list[str]) -> tuple[int, int] | None:
    try:
        data = path.read_bytes()
    except OSError as exc:
        errors.append(f"cannot read image {path}: {exc}")
        return None
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        if len(data) < 24 or struct.unpack(">I", data[8:12])[0] != 13 or data[12:16] != b"IHDR":
            errors.append(f"invalid PNG header: {path.as_posix()}")
            return None
        return struct.unpack(">II", data[16:24])
    if data[:2] != b"\xff\xd8":
        errors.append(f"unsupported image format: {path.as_posix()}")
        return None
    offset = 2
    sof_markers = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
    while offset + 3 < len(data):
        if data[offset] != 0xFF:
            offset += 1
            continue
        while offset < len(data) and data[offset] == 0xFF:
            offset += 1
        if offset >= len(data):
            break
        marker = data[offset]
        offset += 1
        if marker in {0xD8, 0xD9}:
            continue
        if offset + 2 > len(data):
            break
        length = struct.unpack(">H", data[offset : offset + 2])[0]
        if length < 2 or offset + length > len(data):
            break
        if marker in sof_markers and length >= 7:
            height, width = struct.unpack(">HH", data[offset + 3 : offset + 7])
            return width, height
        offset += length
    errors.append(f"JPEG dimensions not found: {path.as_posix()}")
    return None


def linear_channel(value: int) -> float:
    channel = value / 255
    return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4


def luminance(hex_color: str) -> float:
    normalized = hex_color.lstrip("#")
    if len(normalized) == 3:
        normalized = "".join(c * 2 for c in normalized)
    red, green, blue = (int(normalized[i : i + 2], 16) for i in (0, 2, 4))
    return (
        0.2126 * linear_channel(red)
        + 0.7152 * linear_channel(green)
        + 0.0722 * linear_channel(blue)
    )


def contrast_ratio(foreground: str, background: str) -> float:
    high, low = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def parse_css_vars(block: str) -> dict[str, str]:
    return {
        m.group(1): m.group(2).lower()
        for m in re.finditer(r"(--[a-z0-9-]+)\s*:\s*(#[0-9a-fA-F]{3,6})\b", block)
    }


def extract_css_contrast_pairs(css: str, errors: list[str]) -> list[tuple[str, str, str, float]]:
    """Parse real color variables and selector colors directly from docs/assets/css/site.css."""
    dark_split = re.split(r"@media\s*\(\s*prefers-color-scheme\s*:\s*dark\s*\)\s*\{", css, maxsplit=1)
    light_css = dark_split[0]
    dark_css = dark_split[1] if len(dark_split) > 1 else ""

    light_root = re.search(r":root\s*\{([^}]*)\}", light_css, flags=re.S)
    dark_root = re.search(r":root\s*\{([^}]*)\}", dark_css, flags=re.S)
    if not light_root or not dark_root:
        errors.append("site.css must define :root variables for both light and dark color schemes")
        return []

    lv = parse_css_vars(light_root.group(1))
    dv = {**lv, **parse_css_vars(dark_root.group(1))}

    dark_link_match = re.search(r"(?m)^\s*a\s*\{[^}]*color\s*:\s*(#[0-9a-fA-F]{3,6})", dark_css)
    hero_eyebrow_match = re.search(
        r"\.hero\s+\.eyebrow\s*\{[^}]*color\s*:\s*(#[0-9a-fA-F]{3,6})", light_css
    )
    hero_summary_match = re.search(
        r"\.hero__summary\s*\{[^}]*color\s*:\s*(#[0-9a-fA-F]{3,6})", light_css
    )

    required_vars = [
        ("light --ink", lv.get("--ink")),
        ("light --muted", lv.get("--muted")),
        ("light --canvas", lv.get("--canvas")),
        ("light --paper", lv.get("--paper")),
        ("light --copper-800", lv.get("--copper-800")),
        ("light --copper-500", lv.get("--copper-500")),
        ("light --espresso-950", lv.get("--espresso-950")),
        ("dark --ink", dv.get("--ink")),
        ("dark --muted", dv.get("--muted")),
        ("dark --canvas", dv.get("--canvas")),
        ("dark --paper", dv.get("--paper")),
        ("dark link color", dark_link_match.group(1) if dark_link_match else None),
        ("hero eyebrow color", hero_eyebrow_match.group(1) if hero_eyebrow_match else None),
        ("hero summary color", hero_summary_match.group(1) if hero_summary_match else None),
    ]
    missing = [name for name, val in required_vars if not val]
    if missing:
        errors.append(f"site.css missing required live palette colors: {', '.join(missing)}")
        return []

    return [
        ("light body ink on canvas", lv["--ink"], lv["--canvas"], 4.5),
        ("light muted on canvas", lv["--muted"], lv["--canvas"], 4.5),
        ("light link on canvas", lv["--copper-800"], lv["--canvas"], 4.5),
        ("light link on paper", lv["--copper-800"], lv["--paper"], 4.5),
        ("primary button text on copper", lv["--espresso-950"], lv["--copper-500"], 4.5),
        ("hero eyebrow on espresso", hero_eyebrow_match.group(1), lv["--espresso-950"], 4.5),
        ("hero summary on espresso", hero_summary_match.group(1), lv["--espresso-950"], 4.5),
        ("dark body ink on canvas", dv["--ink"], dv["--canvas"], 4.5),
        ("dark muted on canvas", dv["--muted"], dv["--canvas"], 4.5),
        ("dark link on canvas", dark_link_match.group(1), dv["--canvas"], 4.5),
        ("dark link on paper", dark_link_match.group(1), dv["--paper"], 4.5),
    ]


def extract_targets(text: str) -> list[str]:
    targets = [m.group("target").strip() for m in MARKDOWN_LINK.finditer(text)]
    targets.extend(m.group("target").strip() for m in HTML_LINK.finditer(text))
    return targets


def liquid_path(target: str) -> str | None:
    match = LIQUID_URL.fullmatch(target.strip())
    return match.group("path") if match else None


def validate_internal_target(
    *, target: str, source: Path, repo: Path, permalink_map: dict[str, Path], errors: list[str]
) -> None:
    if not target or target.startswith(("#", "mailto:", "tel:")):
        return
    if target.strip() == "{{ page.url | absolute_url }}":
        return
    lt = liquid_path(target)
    if "{{" in target or "{%" in target:
        if lt is None:
            errors.append(f"unsupported Liquid URL in {relative(source, repo)}: {target}")
            return
        target = lt
    parsed = urlsplit(target)
    if parsed.scheme:
        if parsed.scheme != "https":
            errors.append(f"non-HTTPS public URL in {relative(source, repo)}: {target}")
        if parsed.hostname in {"localhost", "127.0.0.1"}:
            errors.append(f"local-only URL in {relative(source, repo)}: {target}")
        return
    path = parsed.path
    if not path:
        return
    if "\\" in path or re.match(r"^[A-Za-z]:", path):
        errors.append(f"workstation path in {relative(source, repo)}: {target}")
        return
    if ".." in Path(path).parts:
        errors.append(f"parent-directory escape in {relative(source, repo)}: {target}")
        return
    if path.startswith("/"):
        if path.startswith(f"{EXPECTED_BASEURL}/") or path == EXPECTED_BASEURL:
            path = path[len(EXPECTED_BASEURL) :] or "/"
        if path in permalink_map:
            return
        if (repo / "docs" / path.lstrip("/")).is_file():
            return
        errors.append(f"unresolved site route in {relative(source, repo)}: {target}")
        return
    candidate = (source.parent / path).resolve()
    try:
        candidate.relative_to(repo.resolve())
    except ValueError:
        errors.append(f"link escapes repository in {relative(source, repo)}: {target}")
        return
    if not candidate.is_file():
        errors.append(f"missing local target in {relative(source, repo)}: {target}")


def check_required_files(repo: Path, errors: list[str]) -> None:
    for path_text in REQUIRED_TEXT_FILES:
        path = repo / path_text
        if not path.is_file():
            errors.append(f"missing documentation surface: {path_text}")
        else:
            read_text(path, errors)


def check_config(repo: Path, errors: list[str]) -> None:
    config = parse_simple_yaml(read_text(repo / "docs/_config.yml", errors))
    for key, value in {
        "url": EXPECTED_ORIGIN,
        "baseurl": EXPECTED_BASEURL,
        "title": "Impactful Tom",
    }.items():
        if config.get(key) != value:
            errors.append(f"docs/_config.yml must set {key}: {value}")
    if not config.get("description"):
        errors.append("docs/_config.yml must set a description")


def check_pages(repo: Path, errors: list[str]) -> dict[str, Path]:
    permalink_map: dict[str, Path] = {}
    for path_text in PAGE_FILES:
        path = repo / path_text
        if not path.is_file():
            continue
        fm, body = parse_front_matter(path, errors)
        for key in ("layout", "title", "description", "permalink"):
            if not fm.get(key):
                errors.append(f"{path_text} front matter must set {key}")
        permalink = fm.get("permalink")
        if permalink:
            if permalink in permalink_map:
                errors.append(f"duplicate permalink {permalink}: {path_text}")
            permalink_map[permalink] = path
        body_no_fences = re.sub(r"```.*?```", "", body, flags=re.S)
        if fm.get("hide_page_title", "").lower() == "true":
            if len(re.findall(r"<h1\b", body_no_fences, flags=re.I)) != 1:
                errors.append(f"{path_text} must provide exactly one content h1")
        elif re.search(r"^#\s+", body_no_fences, flags=re.M):
            errors.append(f"{path_text} duplicates the layout-provided h1")

    expected_routes = {
        "/",
        "/getting-started/",
        "/install/",
        "/boundaries/",
        "/evidence/",
        "/troubleshooting/",
        "/404.html",
    }
    for route in sorted(expected_routes - set(permalink_map)):
        errors.append(f"missing Pages permalink: {route}")
    return permalink_map


def check_layout_and_css(repo: Path, errors: list[str]) -> None:
    layout = read_text(repo / "docs/_layouts/default.html", errors)
    css = read_text(repo / "docs/assets/css/site.css", errors)

    for marker in [
        '<a class="skip-link" href="#main-content">',
        '<main id="main-content"',
        'aria-label="Primary navigation"',
        'aria-label="Footer navigation"',
        'rel="canonical"',
        "page.url | absolute_url",
        'property="og:title"',
        'property="og:description"',
        'property="og:url"',
        'property="og:image"',
        'property="og:image:type"',
        'name="twitter:card"',
        "impactful-tom-social-card.jpg",
        "'/assets/css/site.css' | relative_url",
    ]:
        if marker not in layout:
            errors.append(f"layout missing required marker: {marker}")

    if len(re.findall(r"<main\b", layout, flags=re.I)) != 1:
        errors.append("layout must contain exactly one main landmark")

    for marker in [
        ":focus-visible",
        "@media (max-width:",
        "@media (prefers-reduced-motion: reduce)",
        "outline:",
        "text-underline-offset:",
    ]:
        if marker not in css:
            errors.append(f"stylesheet missing required marker: {marker}")
    if re.search(r"outline\s*:\s*(?:none|0(?:\D|$))", css, flags=re.I):
        errors.append("stylesheet suppresses focus outlines")
    if "box-shadow: 0 0 0 6px" not in css:
        errors.append("focus treatment must include a two-color outer ring")

    for label, fg, bg, minimum in extract_css_contrast_pairs(css, errors):
        ratio = contrast_ratio(fg, bg)
        if ratio < minimum:
            errors.append(
                f"live site.css {label} contrast {ratio:.2f}:1 ({fg} on {bg}) is below {minimum:.1f}:1"
            )


def check_links(repo: Path, permalink_map: dict[str, Path], errors: list[str]) -> None:
    surfaces = [
        repo / "README.md",
        repo / "START-HERE.md",
        repo / "HOST-MATRIX.md",
        repo / "CHANGELOG.md",
        repo / "SUPPORT.md",
        repo / "SECURITY.md",
        *[repo / path for path in PAGE_FILES],
        repo / "docs/_layouts/default.html",
    ]
    for source in surfaces:
        if not source.is_file():
            continue
        text = read_text(source, errors)
        for target in extract_targets(text):
            validate_internal_target(
                target=target, source=source, repo=repo, permalink_map=permalink_map, errors=errors
            )


def check_public_claims_and_version(repo: Path, version: str, errors: list[str]) -> None:
    release_tag = f"v{version}"
    release_url = f"https://github.com/Stunspot/impactful-tom/releases/tag/{release_tag}"

    readme = read_text(repo / "README.md", errors)
    if release_url not in readme:
        errors.append(f"README missing current release link: {release_url}")

    install_doc = read_text(repo / "docs/installing-and-maintaining.md", errors)
    if release_url not in install_doc:
        errors.append(f"docs/installing-and-maintaining.md missing current release link: {release_url}")

    evidence_doc = read_text(repo / "docs/provenance-and-verification.md", errors)
    if release_url not in evidence_doc:
        errors.append(f"docs/provenance-and-verification.md missing current release link: {release_url}")

    layout = read_text(repo / "docs/_layouts/default.html", errors)
    if release_url not in layout:
        errors.append(f"docs/_layouts/default.html missing current release link: {release_url}")

    changelog = read_text(repo / "CHANGELOG.md", errors)
    if not re.search(rf"^##\s+{re.escape(version)}\b", changelog, flags=re.M):
        errors.append(f"CHANGELOG.md missing section for version {version}")

    for policy_file in ("DATA-AND-PRIVACY.md", "SECURITY.md"):
        policy_text = read_text(repo / policy_file, errors)
        if f"Impactful Tom {version}" not in policy_text:
            errors.append(f"{policy_file} must reference current version 'Impactful Tom {version}'")

    for path_text in ["README.md", "START-HERE.md", "HOST-MATRIX.md", *PAGE_FILES]:
        path = repo / path_text
        if not path.is_file():
            continue
        text = read_text(path, errors)
        for label, pattern in STALE_PATTERNS.items():
            if pattern.search(text):
                errors.append(f"stale or blocker copy '{label}' in {path_text}")

    warning_pattern = re.compile(
        r"\b(?:machine[ -]impression|unofficial|not\s+affiliat|parod(?:y|ic)|fair\s+use)\b",
        flags=re.I,
    )
    for path_text in [
        "README.md",
        "START-HERE.md",
        "docs/index.md",
        "docs/getting-started.md",
        "docs/installing-and-maintaining.md",
        "docs/troubleshooting.md",
    ]:
        text = read_text(repo / path_text, errors)
        if warning_pattern.search(text):
            errors.append(f"warning-label language found in customer surface: {path_text}")

    notice = read_text(repo / "NOTICE.md", errors)
    for marker in [
        "Impactful Tom is a Collaborative Dynamics Augment",
        "independently produced",
        "not an official or endorsed product of any third party",
        "generates its own output",
    ]:
        if marker.lower() not in notice.lower():
            errors.append(f"NOTICE.md missing centralized legal marker: {marker}")


def check_accessibility_and_images(repo: Path, errors: list[str]) -> None:
    for path_text in [*PAGE_FILES, "README.md"]:
        path = repo / path_text
        if not path.is_file():
            continue
        text = read_text(path, errors)
        if re.search(r"\bclick here\b|\bclick the (?:image|button|link)\b", text, flags=re.I):
            errors.append(f"pointer-only instruction in {path_text}")
        for img_tag in re.findall(r"<img\b[^>]*>", text, flags=re.I):
            if not re.search(r"\balt=(?:\"[^\"]*\"|'[^']*')", img_tag, flags=re.I):
                errors.append(f"HTML image missing alt text in {path_text}")
            if re.search(r"\balt=(?:\"\"|'')", img_tag, flags=re.I) and not re.search(
                r'\baria-hidden=(?:"true"|\'true\')', img_tag, flags=re.I
            ):
                errors.append(f"decorative HTML image missing aria-hidden=true in {path_text}")

    for path_text, (expected_w, expected_h, max_bytes) in IMAGE_CONTRACTS.items():
        path = repo / path_text
        if not path.is_file():
            errors.append(f"missing visual asset: {path_text}")
            continue
        dims = image_dimensions(path, errors)
        if dims and dims != (expected_w, expected_h):
            errors.append(
                f"{path_text} is {dims[0]}x{dims[1]}, expected {expected_w}x{expected_h}"
            )
        if path.stat().st_size > max_bytes:
            errors.append(f"{path_text} exceeds {max_bytes} bytes")

    mark = repo / "plugins/impactful-tom/assets/founder-constraint-mark.png"
    if not mark.is_file():
        errors.append("missing plugin mark: plugins/impactful-tom/assets/founder-constraint-mark.png")
    else:
        dims = image_dimensions(mark, errors)
        if dims and dims[0] != dims[1]:
            errors.append(f"plugin mark must be square (got {dims[0]}x{dims[1]})")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    repo = args.repo.resolve()
    errors: list[str] = []

    check_required_files(repo, errors)
    version = expected_release_version(repo, errors)
    check_config(repo, errors)
    permalink_map = check_pages(repo, errors)
    check_layout_and_css(repo, errors)
    check_links(repo, permalink_map, errors)
    if version != "<invalid>":
        check_public_claims_and_version(repo, version, errors)
    check_accessibility_and_images(repo, errors)

    return emit("documentation_site", errors)


if __name__ == "__main__":
    raise SystemExit(main())
