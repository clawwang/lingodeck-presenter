# LingoDeck Style Presets

This document contains predefined style presets that can be presented to the user for selection. The chosen preset will determine the visual theme of the generated presentation.

When the user requests to create a presentation, you MUST ask them to choose one of the following styles.

---

### Option A: Dark (Default)

**Description:** A modern, developer-focused dark theme inspired by platforms like Vercel and Linear. Uses high-contrast text, a deep blue-gray background, and a vibrant orange accent color.

**Best for:** Technical presentations, internal reviews, developer conferences.

**CSS Variables (for `generate.py` script):**
```json
{
  "--background":  "#212737",
  "--foreground":  "#eaedf3",
  "--accent":      "#ff6b01",
  "--muted":       "#343f60",
  "--border":      "#3d4663",
  "--surface":     "#2a3249",
  "--body-bg":     "#111520",
  "--cover-bg":    "linear-gradient(135deg, #1a2035 0%, #212737 60%, #2a1f3d 100%)"
}
```

### Option B: Light

**Description:** A clean, professional, and highly readable light theme. Ideal for printing and broad audiences. Uses classic black text on a white background with a professional blue accent.

**Best for:** Academic papers, official reports, printing, general-purpose presentations.

**CSS Variables (for `generate.py` script):**
```json
{
  "--background":  "#fdfdfd",
  "--foreground":  "#282728",
  "--accent":      "#006cac",
  "--muted":       "#e6e6e6",
  "--border":      "#ece9e9",
  "--surface":     "#f4f4f4",
  "--body-bg":     "#e8e8e8",
  "--cover-bg":    "linear-gradient(135deg, #e8f0fe 0%, #fdfdfd 60%, #fce8e6 100%)"
}
```

### Option C: Corporate

**Description:** A formal and trustworthy theme designed for business contexts. It uses a clean white background, dark navy blue text for gravitas, and a muted gold accent for a touch of elegance.

**Best for:** Business plans, investor pitches, corporate strategy meetings, sales presentations.

**CSS Variables (for `generate.py` script):**
```json
{
  "--background":  "#ffffff",
  "--foreground":  "#1d2c4e",
  "--accent":      "#c9a46a",
  "--muted":       "#f0f2f5",
  "--border":      "#e4e6eb",
  "--surface":     "#f8f9fa",
  "--body-bg":     "#dce1e9",
  "--cover-bg":    "linear-gradient(135deg, #f8f9fa 0%, #ffffff 100%)"
}
```
