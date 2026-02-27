#!/usr/bin/env python3
"""
LingoDeck generate.py
---------------------
Injects user-provided slide HTML blocks into the base template and applies
the selected style preset. Outputs a single, self-contained HTML file.

Usage:
    python3 generate.py \
        --slides  /path/to/slides_content.html \
        --preset  dark|light|corporate \
        --title   "My Presentation Title" \
        --output  /path/to/output.html

The `--slides` file should contain ONLY the <section class="slide ..."> blocks,
one after another, with no surrounding HTML.
"""

import argparse
import json
import re
import sys
from pathlib import Path

# ── Paths ────────────────────────────────────────────────────────────────────
SKILL_DIR   = Path(__file__).resolve().parent.parent
TEMPLATE    = SKILL_DIR / "assets" / "templates" / "base.html"
PRESETS_DOC = SKILL_DIR / "references" / "STYLE_PRESETS.md"

# ── Style Presets (mirrored from STYLE_PRESETS.md) ───────────────────────────
PRESETS = {
    "dark": {
        "--background":  "#212737",
        "--foreground":  "#eaedf3",
        "--accent":      "#ff6b01",
        "--muted":       "#343f60",
        "--border":      "#3d4663",
        "--surface":     "#2a3249",
        "--surface-2":   "#323b56",
        "--body-bg":     "#111520",
        "--cover-bg":    "linear-gradient(135deg, #1a2035 0%, #212737 60%, #2a1f3d 100%)",
    },
    "light": {
        "--background":  "#fdfdfd",
        "--foreground":  "#282728",
        "--accent":      "#006cac",
        "--muted":       "#e6e6e6",
        "--border":      "#ece9e9",
        "--surface":     "#f4f4f4",
        "--surface-2":   "#ebebeb",
        "--body-bg":     "#e8e8e8",
        "--cover-bg":    "linear-gradient(135deg, #e8f0fe 0%, #fdfdfd 60%, #fce8e6 100%)",
    },
    "corporate": {
        "--background":  "#ffffff",
        "--foreground":  "#1d2c4e",
        "--accent":      "#c9a46a",
        "--muted":       "#f0f2f5",
        "--border":      "#e4e6eb",
        "--surface":     "#f8f9fa",
        "--surface-2":   "#f0f2f5",
        "--body-bg":     "#dce1e9",
        "--cover-bg":    "linear-gradient(135deg, #f8f9fa 0%, #ffffff 100%)",
    },
}


def apply_preset(html: str, preset_name: str) -> str:
    """Inject CSS variable overrides into the <style> block of the template."""
    preset = PRESETS.get(preset_name.lower(), PRESETS["dark"])

    # Build a :root override block
    override_lines = ["    :root {"]
    for k, v in preset.items():
        override_lines.append(f"      {k}: {v};")
    override_lines.append("    }")
    override_block = "\n".join(override_lines)

    # Insert right before the closing </style> tag of the first <style> block
    html = html.replace(
        "/* ===== END PRESET OVERRIDE ===== */",
        f"{override_block}\n    /* ===== END PRESET OVERRIDE ===== */"
    )

    # Also update body background and cover gradient in JS section
    body_bg   = preset["--body-bg"]
    cover_bg  = preset["--cover-bg"]
    html = html.replace(
        "/* PRESET_BODY_BG */",
        f"document.body.style.background = '{body_bg}';"
    )
    html = html.replace(
        "/* PRESET_COVER_BG */",
        f"el.style.background = '{cover_bg}';"
    )

    return html


def inject_slides(html: str, slides_html: str, title: str) -> str:
    """Replace the example slides in the template with user-provided slides."""
    # Replace the <title> tag
    html = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", html)

    # Find the marker comments in the template and replace the content between them
    start_marker = "<!-- ===== SLIDES START ===== -->"
    end_marker   = "<!-- ===== SLIDES END ===== -->"

    if start_marker not in html or end_marker not in html:
        # Fallback: replace everything between <body ...> and </body>
        # that is not the toolbar or script
        print("[WARN] Slide markers not found in template. Using fallback injection.", file=sys.stderr)
        html = re.sub(
            r"(<!-- TOOLBAR -->.*?<!-- /TOOLBAR -->)(.*?)(<!-- SCRIPTS -->)",
            rf"\1\n{slides_html}\n\3",
            html,
            flags=re.DOTALL
        )
        return html

    before = html[:html.index(start_marker) + len(start_marker)]
    after  = html[html.index(end_marker):]
    return f"{before}\n\n{slides_html}\n\n{after}"


def main():
    parser = argparse.ArgumentParser(description="LingoDeck HTML Generator")
    parser.add_argument("--slides",  required=True, help="Path to the slides HTML file")
    parser.add_argument("--preset",  default="dark", choices=["dark", "light", "corporate"])
    parser.add_argument("--title",   default="LingoDeck Presentation")
    parser.add_argument("--output",  required=True, help="Path for the output HTML file")
    args = parser.parse_args()

    # Read base template
    if not TEMPLATE.exists():
        print(f"[ERROR] Base template not found: {TEMPLATE}", file=sys.stderr)
        sys.exit(1)
    template_html = TEMPLATE.read_text(encoding="utf-8")

    # Read slides content
    slides_path = Path(args.slides)
    if not slides_path.exists():
        print(f"[ERROR] Slides file not found: {slides_path}", file=sys.stderr)
        sys.exit(1)
    slides_html = slides_path.read_text(encoding="utf-8")
    # Strip any slide markers that might be present in the content file
    import re as _re
    slides_html = _re.sub(r'<!-- ===== SLIDES (START|END) ===== -->', '', slides_html).strip()

    # Process
    output_html = apply_preset(template_html, args.preset)
    output_html = inject_slides(output_html, slides_html, args.title)

    # Write output
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output_html, encoding="utf-8")

    print(f"[OK] Generated: {output_path}")
    print(f"     Preset:    {args.preset}")
    print(f"     Title:     {args.title}")


if __name__ == "__main__":
    main()
