# LingoDeck Presenter

> **Make slides by talking, not clicking.**

LingoDeck is an AI Agent Skill that generates professional, web-based presentations from natural language descriptions. It converts the complex, GUI-driven task of creating slide decks into a simple, structured, code-based workflow — no PowerPoint, no Keynote, no drag-and-drop.

## The Core Idea

The key insight is to **separate content from design**. This skill provides a robust, aesthetically pleasing HTML/CSS template. The AI's only job is to populate this template with your content. This converts a design problem into a content-and-logic problem, which is what Large Language Models excel at.

The output is a single, self-contained HTML file. Open it in any browser, and click the built-in **"Export PDF"** button to get a pixel-perfect PDF.

## How to Use

Tell the AI what you want:

> "请基于 LingoDeck 模板，帮我生成一份演示文稿。第 1 页封面，标题是 Phoenix 项目，副标题是下一代客户关系管理平台。第 2 页两栏对比，左边是市场机会，右边是内部挑战……"

The AI will:
1. Ask you to choose a style (Dark / Light / Corporate)
2. Generate the slide HTML
3. Run the build pipeline (`generate.py` → `validate.py`)
4. Deliver a ready-to-use `.html` file

## Structure

```
lingodeck-presenter/
├── SKILL.md                        ← AI execution instructions (frontmatter + workflow)
├── README.md                       ← This file
├── assets/
│   └── templates/
│       └── base.html               ← Base HTML/CSS template (AstroPaper-inspired)
├── scripts/
│   ├── run_main.py                 ← Unified pipeline entry point
│   ├── generate.py                 ← Injects slides + applies theme preset
│   └── validate.py                 ← Structural validation (5 checks)
├── references/
│   ├── STYLE_PRESETS.md            ← 3 theme presets: Dark, Light, Corporate
│   ├── BLOCK_REFERENCE.md          ← All available slide layouts and content blocks
│   └── TROUBLESHOOTING.md          ← Common errors and solutions
└── examples/
    └── example-presentation.html  ← A complete 7-slide example
```

## Style Presets

| Preset | Description | Best For |
| :--- | :--- | :--- |
| **Dark** | Modern, high-contrast, orange accent | Tech talks, internal reviews |
| **Light** | Clean, readable, blue accent | Reports, academic, printing |
| **Corporate** | Formal, navy + gold | Investor pitches, business plans |

## Available Slide Layouts

| Layout | Class | Purpose |
| :--- | :--- | :--- |
| Cover | `.slide.cover` | Title and closing slides |
| Section | `.slide.section` | Chapter transition slides |
| Content | `.slide.content` | Standard content (default) |
| Two-Column | `.slide.two-col` | Side-by-side comparison |
| Image Only | `.slide.image-only` | Full-bleed visual slides |

## PDF Export

The generated HTML file includes a built-in **"Export PDF"** button that triggers the browser's print function with pre-configured `@media print` CSS. The output is pixel-perfect: what you see on screen is exactly what you get in the PDF.

**Keyboard shortcut:** `Cmd+P` (Mac) / `Ctrl+P` (Windows) → Save as PDF

## Philosophy

This approach converts all design decisions into mathematical/structural problems:
- **Layout** → choose a layout class
- **Color** → choose a preset
- **Typography** → handled by the template
- **Spacing** → handled by the template

The only thing left for the human is: **what do you want to say?**
