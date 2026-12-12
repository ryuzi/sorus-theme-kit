#!/usr/bin/env python3
"""SORUS custom-theme validator (kit version).

Checks a theme directory against the SORUS theme development spec
(docs/theme_development_spec.md in ryuzi/sorus) plus the kit's quality
rules (WCAG AA contrast for the token pairs that carry text).

Usage:
    python3 validate.py <theme-dir>

Exit code 0 = no errors (warnings allowed), 1 = errors found.
Rules implemented:
  theme.json
    - only the 5 allowed keys (name, description, color_scheme, order, layout)
    - name.ja / description.ja required, .en required by the kit (spec: recommended)
    - color_scheme in {light, dark, "light dark"}
    - order is an integer; kit warns when < 100 (builtin themes use 10-40)
    - layout keys/values restricted to the spec's enumerations
  theme.css
    - forbidden: @import, @layer, color-scheme property, http:/https: or
      protocol-relative URLs outside comments, expression(), behavior
    - :root defines all 19 tokens; when color_scheme includes dark, the
      top-level @media (prefers-color-scheme: dark) :root redefines the
      11 color tokens
    - selectors use only public classes (tools/allowed_classes.txt).
      Unknown classes are allowed only when scoped under .prose
      (author-defined classes in raw HTML inside articles).
      Bare element selectors (h1, a, code, ...) outside a public class
      are errors. .skip-link / .visually-hidden / .theme-preview-* /
      .cms-lightbox* must not be styled.
    - url(...) references must be relative assets/... paths that exist
  contrast (kit quality rule, WCAG AA)
    - text pairs must reach 4.5:1 in both light and dark token sets:
      fg/bg, fg/surface, fg/accent-soft, muted/bg, muted/surface,
      accent/bg, accent/surface, accent-fg/accent, code-fg/code-bg
    - mark is checked as fg/mark >= 4.5 (text sits on the highlight)
  misc
    - no emoji in theme.json / theme.css
    - total size of the theme directory < 10 MB
"""
import json
import math
import re
import sys
from pathlib import Path

TOKENS_COLOR = ["--bg", "--surface", "--fg", "--muted", "--border", "--accent",
                "--accent-fg", "--accent-soft", "--mark", "--code-bg", "--code-fg"]
TOKENS_FONT = ["--font-body", "--font-heading", "--font-mono"]
TOKENS_SHAPE = ["--radius", "--radius-lg", "--content-width", "--prose-width", "--shadow"]
TOKENS_ALL = TOKENS_COLOR + TOKENS_FONT + TOKENS_SHAPE

LAYOUT_RULES = {
    "header_style": {"inline", "centered", "minimal"},
    "hero_layout": {"stacked", "centered", "split"},
    "article_list": {"grid", "list", "magazine"},
    "doc_nav": {True, False},
    "front_sidebar": {True, False},
}
BUILTIN_IDS = {"modern", "tech", "news", "portal", "portfolio"}
FORBIDDEN_STYLE_CLASSES = ("skip-link", "visually-hidden")
CONTRAST_PAIRS = [
    ("--fg", "--bg"), ("--fg", "--surface"), ("--fg", "--accent-soft"),
    ("--muted", "--bg"), ("--muted", "--surface"),
    ("--accent", "--bg"), ("--accent", "--surface"),
    ("--accent-fg", "--accent"), ("--code-fg", "--code-bg"),
    ("--fg", "--mark"),
]
BARE_ELEMENTS = {"h1", "h2", "h3", "h4", "h5", "h6", "a", "code", "pre",
                 "blockquote", "body", "p", "ul", "ol", "li", "table",
                 "img", "figure", "figcaption", "span", "div", "section",
                 "article", "header", "footer", "nav", "main", "time",
                 "input", "button", "form", "summary", "details"}

errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


# ---------- color helpers ----------

def parse_color(value: str):
    """Return (r, g, b) 0-255 for #rgb/#rrggbb, else None."""
    v = value.strip().lower()
    m = re.fullmatch(r"#([0-9a-f]{3}|[0-9a-f]{6})", v)
    if not m:
        return None
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def luminance(rgb) -> float:
    def f(c: float) -> float:
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b) -> float:
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


# ---------- css helpers ----------

def strip_comments(css: str) -> str:
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def extract_root_vars(css: str, media_dark: bool):
    """Return dict of custom properties defined in :root blocks.

    media_dark=False: :root blocks NOT inside any @media.
    media_dark=True:  :root blocks inside @media (prefers-color-scheme: dark).
    """
    result = {}
    # find @media dark block spans
    dark_spans = []
    for m in re.finditer(r"@media\s*\(\s*prefers-color-scheme\s*:\s*dark\s*\)\s*\{", css):
        start = m.end() - 1
        depth, i = 0, start
        while i < len(css):
            if css[i] == "{":
                depth += 1
            elif css[i] == "}":
                depth -= 1
                if depth == 0:
                    break
            i += 1
        dark_spans.append((start, i))

    def in_dark(pos: int) -> bool:
        return any(s <= pos <= e for s, e in dark_spans)

    for m in re.finditer(r":root\s*\{([^{}]*)\}", css):
        if in_dark(m.start()) != media_dark:
            continue
        for decl in m.group(1).split(";"):
            if ":" in decl:
                k, v = decl.split(":", 1)
                k = k.strip()
                if k.startswith("--"):
                    result[k] = v.strip()
    return result


def extract_selectors(css: str):
    """Yield selector strings (comma-split) from style rules, skipping @-rule headers."""
    css2 = re.sub(r"@font-face\s*\{[^{}]*\}", "", css)
    selectors = []
    for m in re.finditer(r"([^{}]+)\{", css2):
        head = m.group(1).strip()
        if not head or head.startswith("@"):
            continue
        # drop any preceding at-rule statement fragments
        head = head.split(";")[-1].strip()
        for part in head.split(","):
            part = part.strip()
            if part:
                selectors.append(part)
    return selectors


# ---------- main checks ----------

def check_theme_json(theme_dir: Path):
    p = theme_dir / "theme.json"
    if not p.exists():
        err("theme.json is missing")
        return None
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(f"theme.json is not valid JSON: {e}")
        return None
    allowed = {"name", "description", "color_scheme", "order", "layout"}
    for k in data:
        if k not in allowed:
            err(f"theme.json: unknown key '{k}' (SORUS rejects unknown keys)")
    for field in ("name", "description"):
        v = data.get(field)
        if not isinstance(v, dict) or not v.get("ja"):
            err(f"theme.json: {field}.ja is required")
        elif not v.get("en"):
            err(f"theme.json: {field}.en is missing (kit rule: always write en)")
    cs = data.get("color_scheme")
    if cs not in ("light", "dark", "light dark"):
        err(f"theme.json: color_scheme must be light / dark / 'light dark', got {cs!r}")
    order = data.get("order")
    if order is not None:
        if not isinstance(order, int) or isinstance(order, bool):
            err("theme.json: order must be an integer")
        elif order < 100:
            warn(f"theme.json: order={order} (<100 may collide with builtin themes 10-40)")
    layout = data.get("layout") or {}
    if not isinstance(layout, dict):
        err("theme.json: layout must be an object")
    else:
        for k, v in layout.items():
            if k not in LAYOUT_RULES:
                err(f"theme.json: unknown layout key '{k}'")
            elif v not in LAYOUT_RULES[k]:
                err(f"theme.json: layout.{k}={v!r} is not an allowed value")
    return data


def check_css(theme_dir: Path, data, allowed_classes: set[str]):
    p = theme_dir / "theme.css"
    if not p.exists():
        err("theme.css is missing")
        return
    raw = p.read_text(encoding="utf-8")
    css = strip_comments(raw)

    # forbidden constructs (checked on comment-stripped css, like SORUS)
    if re.search(r"@import\b", css):
        err("theme.css: @import is forbidden")
    if re.search(r"@layer\b", css):
        err("theme.css: @layer is forbidden")
    if re.search(r"(?<![\w-])color-scheme\s*:", css):
        err("theme.css: the color-scheme property is forbidden (theme.json decides)")
    scrubbed = re.sub(r'\[[^\]]*"[^"]*"[^\]]*\]', "[]", css)  # attribute values
    if re.search(r"https?:", scrubbed) or re.search(r"url\(\s*['\"]?//", scrubbed):
        err("theme.css: external URLs (http:/https:/protocol-relative) are forbidden")
    if re.search(r"expression\s*\(|behavior\s*:", css):
        err("theme.css: expression()/behavior are forbidden")

    # tokens
    light_vars = extract_root_vars(css, media_dark=False)
    for t in TOKENS_ALL:
        if t not in light_vars:
            err(f"theme.css: token {t} is not defined in :root")
    cs = (data or {}).get("color_scheme", "")
    dark_vars = extract_root_vars(css, media_dark=True)
    if "dark" in cs:
        for t in TOKENS_COLOR:
            if t not in dark_vars:
                err(f"theme.css: dark token {t} is not redefined in @media (prefers-color-scheme: dark) :root")

    # selectors
    class_re = re.compile(r"\.(-?[_a-zA-Z]+[_a-zA-Z0-9-]*)")
    pattern_ok = (re.compile(r"^toc-level-[2-6]$"), re.compile(r"^gallery-layout-.+$"))
    for sel in extract_selectors(css):
        classes = class_re.findall(sel)
        for c in classes:
            if c in FORBIDDEN_STYLE_CLASSES or c.startswith("theme-preview") or c.startswith("cms-lightbox"):
                err(f"theme.css: selector '{sel}' styles .{c}, which themes must not change")
            elif c in allowed_classes or any(p.match(c) for p in pattern_ok):
                pass
            elif ".prose" in sel:
                pass  # author-defined classes inside articles, scoped under .prose
            else:
                err(f"theme.css: selector '{sel}' uses non-public class .{c}")
        # bare element selector as the FIRST compound: a plain element with
        # no class/id/attribute attached (main.container is fine - the class
        # scopes it; plain h2 or main is not)
        first = re.split(r"[\s>+~]+", sel)[0]
        m = re.match(r"^([a-z][a-z0-9]*)", first)
        if (m and m.group(1) in BARE_ELEMENTS
                and not any(ch in first for ch in (".", "#", "["))):
            err(f"theme.css: bare element selector in '{sel}' (scope it under a public class, e.g. .prose h2)")

    # url() references
    for m in re.finditer(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", css):
        ref = m.group(1).strip()
        if ref.startswith("data:"):
            # SVG data URIs (filters, small graphics) are an official technique
            # (spec section 4/6, decided 2026-12-12). Other data URIs bloat the
            # stylesheet, so they still earn a warning.
            if not ref.startswith("data:image/svg+xml"):
                warn(f"theme.css: non-SVG data: URL used ({ref[:40]}...) - prefer assets/ files; SVG data URIs are fine")
            continue
        if not ref.startswith("assets/"):
            err(f"theme.css: url({ref}) must be a relative assets/... path")
        elif not (theme_dir / ref).exists():
            err(f"theme.css: referenced asset does not exist: {ref}")

    # contrast
    def check_pairs(vars_: dict, label: str):
        for fg_tok, bg_tok in CONTRAST_PAIRS:
            fv, bv = vars_.get(fg_tok), vars_.get(bg_tok)
            if fv is None or bv is None:
                continue
            fc, bc = parse_color(fv), parse_color(bv)
            if fc is None or bc is None:
                warn(f"{label}: contrast not checked for {fg_tok}/{bg_tok} (non-hex value)")
                continue
            r = contrast(fc, bc)
            if r < 4.5:
                err(f"{label}: contrast {fg_tok} on {bg_tok} = {r:.2f}:1 (< 4.5 AA)")

    check_pairs(light_vars, "light")
    if "dark" in cs and dark_vars:
        merged = {**light_vars, **dark_vars}
        check_pairs(merged, "dark")


def has_emoji(text: str) -> bool:
    return any(ord(ch) >= 0x1F000 or (0x2600 <= ord(ch) <= 0x27BF) for ch in text)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    theme_dir = Path(sys.argv[1]).resolve()
    if not theme_dir.is_dir():
        print(f"not a directory: {theme_dir}")
        return 2
    if theme_dir.name in BUILTIN_IDS:
        warn(f"theme id '{theme_dir.name}' collides with a builtin theme id")

    allowed_path = Path(__file__).with_name("allowed_classes.txt")
    allowed = {ln.strip() for ln in allowed_path.read_text().splitlines() if ln.strip()}

    data = check_theme_json(theme_dir)
    check_css(theme_dir, data, allowed)

    total = sum(f.stat().st_size for f in theme_dir.rglob("*") if f.is_file())
    if total >= 10 * 1024 * 1024:
        err(f"total size {total/1e6:.1f} MB is not under 10 MB")
    for name in ("theme.json", "theme.css"):
        f = theme_dir / name
        if f.exists() and has_emoji(f.read_text(encoding="utf-8")):
            err(f"{name}: emoji are not allowed")

    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"\n{theme_dir.name}: {len(errors)} error(s), {len(warnings)} warning(s), total {total/1024:.0f} KB")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
