# LingoDeck Block Reference

This document is the definitive reference for all available slide layouts and content blocks in the LingoDeck system. The AI should consult this document to understand how to structure the HTML for the user's content.

---

## 1. Slide Layouts (Layout Variants)

Each slide is a `<section>` element with the base class `.slide` and a **single** layout class that defines its primary structure and purpose.

| Layout Class | HTML Tag | Purpose & Description |
| :--- | :--- | :--- |
| `.cover` | `<section class="slide cover">` | **Title/Cover Slide:** For the presentation's opening and closing slides. All content is vertically and horizontally centered. Typically contains a `<h1>` and a `.slide-subtitle`. |
| `.section` | `<section class="slide section">` | **Section Transition Slide:** Used to introduce a new part of the presentation. Features a prominent left border and is best for a large `<h1>` and an optional `.slide-subtitle`. |
| `.content` | `<section class="slide content">` | **Standard Content Slide:** The default layout for most slides. Content flows from top to bottom. Suitable for text, lists, images, and most content blocks. |
| `.two-col` | `<section class="slide two-col">` | **Two-Column Slide:** A specialized layout that expects a `.cols` container with two `.col` children for a side-by-side comparison or layout. |
| `.image-only`| `<section class="slide image-only">`| **Full-Bleed Image Slide:** Has no padding. A single `<img>` tag placed inside will fill the entire slide. Ideal for impactful visual slides. |

---

## 2. Content Blocks (Components)

These are modular components that can be placed inside any slide layout (except `.image-only`) to structure content.

| Block Class | Element(s) | Purpose & Usage |
| :--- | :--- | :--- |
| `.slide-eyebrow` | `<p>` | A small, uppercase subtitle, usually in the accent color. Placed before a `<h1>` or `<h2>`. |
| `.slide-subtitle`| `<p>` | A larger, secondary subtitle, typically used on `.cover` or `.section` slides after the main `<h1>`. |
| `.cols` / `.col` | `<div>` | **Multi-Column Container:** The parent is `.cols`. Each child `<div class="col">` becomes a column. Use `.col-2` to make a column twice as wide as others. |
| `.card` | `<div>` | **Card:** A bordered box with a distinct background. Perfect for grouping related information. Use `.card.accent-border` for a card with a left accent border. |
| `.card-grid` | `<div>` | **Card Grid:** A container that automatically arranges multiple `.card` elements into a responsive grid. |
| `.callout` | `<div>` | **Callout/Highlight Box:** A visually distinct block with a colored background and border to emphasize a key message or quote. |
| `.code-block` | `<div>` | **Code Block:** A container for displaying formatted code snippets. Must contain a `<pre>` tag inside. The script should handle basic syntax highlighting by wrapping keywords/strings in `<span class="token-...">`. |
| `.data-table` | `<table>` | **Data Table:** For displaying tabular data. Use standard `<thead>`, `<tbody>`, `<tr>`, `<th>`, `<td>` tags. |
| `.img-block` | `<div>` | **Image Container:** A flexible container for images that ensures proper spacing and borders. Wrap your `<img>` tag inside this div. |
| `.stat` | `<div>` | **Statistic:** For displaying a large, impactful number. Contains a `<span class="stat-value">` for the number and a `<span class="stat-label">` for the description. |
| `.timeline` | `<div>` | **Timeline Container:** A container for a vertical list of events. Each event is a `.timeline-item` which contains a `.timeline-dot` and `.timeline-content`. |
| `.slide-footer` | `<div>` | **Footer:** A container for footer content, positioned at the bottom of the slide. |
| `.slide-num` | `<div>` | **Slide Number:** A simple container for the slide number, typically placed inside the footer or at the bottom right. |
