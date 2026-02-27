#!/usr/bin/env python3
"""
LingoDeck validate.py
---------------------
Validates a generated LingoDeck HTML file for structural integrity.
Checks for:
  1. Correct number of slides (non-zero)
  2. Each slide has a valid layout class
  3. No unclosed HTML tags within slides
  4. No empty slides (slides with no meaningful content)
  5. Presence of required template sections (toolbar, print CSS, export script)

Usage:
    python3 validate.py --file /path/to/presentation.html
    python3 validate.py --file /path/to/presentation.html --strict

Exit codes:
    0 = All checks passed
    1 = One or more checks failed (details printed to stdout)
"""

import argparse
import re
import sys
from pathlib import Path

VALID_LAYOUT_CLASSES = {"cover", "section", "content", "two-col", "image-only"}
REQUIRED_MARKERS = [
    ("Toolbar",       'id="toolbar"'),
    ("Export button", 'exportPDF()'),
    ("Print CSS",     '@media print'),
    ("Slide class",   'class="slide'),
]


def check_required_markers(html: str) -> list[str]:
    """Ensure essential template sections are present."""
    errors = []
    for name, marker in REQUIRED_MARKERS:
        if marker not in html:
            errors.append(f"MISSING required section: {name} (expected to find '{marker}')")
    return errors


def extract_slides(html: str) -> list[str]:
    """Extract all <section class="slide ..."> blocks from the HTML."""
    # Only search within the body (after <body), skip CSS comments
    body_match = re.search(r'<body[^>]*>(.*)</body>', html, re.DOTALL | re.IGNORECASE)
    body = body_match.group(1) if body_match else html

    # Match opening <section class="slide..."> to its closing </section>
    # Exclude the CSS comment pseudo-tag by requiring the class to NOT contain spaces+dots
    pattern = re.compile(
        r'<section\s+class="slide(?!\s*\.\.\.)[^"]*"[^>]*>.*?</section>',
        re.DOTALL | re.IGNORECASE
    )
    return pattern.findall(body)


def check_slide_layout_classes(slides: list[str]) -> list[str]:
    """Verify each slide has exactly one valid layout class."""
    errors = []
    for i, slide in enumerate(slides, 1):
        class_match = re.search(r'class="slide([^"]*)"', slide)
        if not class_match:
            errors.append(f"Slide {i}: Cannot parse class attribute.")
            continue
        classes = class_match.group(1).strip().split()
        layout_classes = [c for c in classes if c in VALID_LAYOUT_CLASSES]
        if len(layout_classes) == 0:
            errors.append(
                f"Slide {i}: No valid layout class found. "
                f"Got: {classes}. Valid: {VALID_LAYOUT_CLASSES}"
            )
        elif len(layout_classes) > 1:
            errors.append(
                f"Slide {i}: Multiple layout classes found: {layout_classes}. "
                f"Each slide should have exactly one."
            )
    return errors


def check_empty_slides(slides: list[str]) -> list[str]:
    """Flag slides that contain no meaningful text content."""
    errors = []
    for i, slide in enumerate(slides, 1):
        # Strip all HTML tags and check if any text remains
        text = re.sub(r'<[^>]+>', '', slide).strip()
        if len(text) < 5:  # Less than 5 non-tag characters is considered empty
            errors.append(f"Slide {i}: Appears to be empty (no meaningful text content).")
    return errors


def check_unclosed_tags(slides: list[str]) -> list[str]:
    """Basic check for unclosed HTML tags within slides."""
    errors = []
    # Tags that must be closed
    paired_tags = ["div", "p", "ul", "ol", "li", "table", "thead", "tbody", "tr", "td", "th", "pre"]
    for i, slide in enumerate(slides, 1):
        for tag in paired_tags:
            opens  = len(re.findall(rf'<{tag}[\s>]', slide, re.IGNORECASE))
            closes = len(re.findall(rf'</{tag}>', slide, re.IGNORECASE))
            if opens != closes:
                errors.append(
                    f"Slide {i}: Mismatched <{tag}> tags "
                    f"(opened: {opens}, closed: {closes})."
                )
    return errors


def run_validation(file_path: Path, strict: bool = False) -> bool:
    """Run all validation checks. Returns True if all passed."""
    html = file_path.read_text(encoding="utf-8")
    all_errors = []
    all_warnings = []

    # 1. Required markers
    all_errors.extend(check_required_markers(html))

    # 2. Extract slides
    slides = extract_slides(html)
    if len(slides) == 0:
        all_errors.append("CRITICAL: No slides found in the document.")
        _report(file_path, all_errors, all_warnings)
        return False

    print(f"[INFO] Found {len(slides)} slide(s).")

    # 3. Layout classes
    all_errors.extend(check_slide_layout_classes(slides))

    # 4. Empty slides
    empty_errors = check_empty_slides(slides)
    if strict:
        all_errors.extend(empty_errors)
    else:
        all_warnings.extend(empty_errors)

    # 5. Unclosed tags
    all_errors.extend(check_unclosed_tags(slides))

    return _report(file_path, all_errors, all_warnings)


def _report(file_path: Path, errors: list[str], warnings: list[str]) -> bool:
    passed = len(errors) == 0
    if warnings:
        print(f"\n[WARNINGS] ({len(warnings)} warning(s)):")
        for w in warnings:
            print(f"  ⚠  {w}")
    if errors:
        print(f"\n[FAILED] ({len(errors)} error(s)):")
        for e in errors:
            print(f"  ✗  {e}")
        print(f"\nValidation FAILED for: {file_path}")
    else:
        print(f"\n[PASSED] All checks passed for: {file_path}")
    return passed


def main():
    parser = argparse.ArgumentParser(description="LingoDeck HTML Validator")
    parser.add_argument("--file",   required=True, help="Path to the generated HTML file")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        print(f"[ERROR] File not found: {file_path}", file=sys.stderr)
        sys.exit(1)

    passed = run_validation(file_path, strict=args.strict)
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
