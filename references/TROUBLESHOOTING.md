# LingoDeck Troubleshooting Guide

This guide provides solutions to common problems that may occur during the generation process. If an error occurs, consult this guide first before asking the user for help.

---

### Problem: Generated HTML is blank or malformed.

**Cause:** This is almost always due to a syntax error in the generated HTML, such as a missing closing tag or an unescaped character within the content.

**Solution:**
1.  **Run the Validator:** Immediately call the `validate.py` script on the generated file. It is designed to catch common HTML structural errors.
    ```bash
    python3 /home/ubuntu/skills/lingodeck-presenter/scripts/validate.py --file /path/to/generated.html
    ```
2.  **Isolate the Error:** The validator will report the problematic slide number. Review the user's prompt for that specific slide.
3.  **Check for Special Characters:** Look for characters like `<`, `>`, `{`, `}` in the user's text content that might be breaking the HTML structure. Ensure they are properly escaped (e.g., `&lt;` for `<`).
4.  **Regenerate the Problematic Slide:** Re-generate the HTML for only the single broken slide and carefully check its structure before inserting it back into the full document.

---

### Problem: PDF export looks different from the browser view.

**Cause:** This can happen if the browser's print engine has bugs or if some CSS properties are not correctly handled by the `@media print` query.

**Solution:**
1.  **Verify Viewport:** The template is designed for a `1280x720` logical viewport. The `@page` rule in the CSS should handle this, but ensure no other styles are overriding it.
2.  **Check for Non-Standard Fonts:** If the user requested a special font that is not loaded in the template (`Inter`, `Noto Sans SC`, `JetBrains Mono`), it may not render correctly in the PDF. Revert to the standard fonts.
3.  **Simplify Complex CSS:** If a slide uses very complex CSS (e.g., intricate animations or filters), it might not be printable. Simplify the styling for that specific block. The `validate.py` script can flag potentially problematic CSS.
4.  **Fallback to Screenshot:** As a last resort, if a single slide is impossible to render correctly in PDF, you can use browser tools to take a high-resolution screenshot of that slide and embed it as an image in an `.image-only` slide layout. This is an escape hatch, not a standard procedure.

---

### Problem: The AI is not correctly interpreting the user's layout request.

**Cause:** The user's description may be ambiguous or use non-standard terms for a layout or block.

**Solution:**
1.  **Consult the Block Reference:** Re-read the `BLOCK_REFERENCE.md` file to ensure you are using the correct class names and HTML structures for the requested blocks.
2.  **Ask for Clarification:** If the user's request is genuinely ambiguous (e.g., "make it look like a grid"), you MUST ask for clarification. Present them with the closest available options from the Block Reference.
    > "I can create a grid of cards using the `.card-grid` layout. Is that what you're looking for? Each item in the grid would be a separate card with its own title and text."
3.  **Default to a Simpler Layout:** If you cannot get clarification, default to a simpler, more robust layout. For instance, instead of a complex grid, use a standard `.content` slide with a series of `.card` blocks. It's better to deliver a simpler, correct layout than a broken, complex one.
