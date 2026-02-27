---
name: lingodeck-presenter
description: >
  Creates professional, web-based presentations and slide decks from natural language descriptions, text files, or URLs. 
  Use when the user asks to "make a PPT", "create slides", "build a presentation", or wants to convert a document into a slide deck.
---

# LingoDeck Presenter Skill

This skill generates a self-contained HTML presentation from a user's prompt, which can then be exported to PDF. It follows a strict, script-driven workflow to ensure quality and consistency.

## Execution Flow

The process is divided into distinct phases. Do not skip phases.

### Phase 1: Style Selection

1.  **Acknowledge Request:** Confirm you will use the LingoDeck skill to create the presentation.
2.  **Present Options:** Read the style options from `/home/ubuntu/skills/lingodeck-presenter/references/STYLE_PRESETS.md`.
3.  **Ask User to Choose:** Present the three style options (Dark, Light, Corporate) to the user with their descriptions and ask them to choose one. Do not proceed until the user has made a selection.

    > **Example question:** "I can create the presentation in one of three styles: **Dark** (modern and tech-focused), **Light** (clean and professional), or **Corporate** (formal and elegant). Which style would you prefer?"

### Phase 2: Content Generation

1.  **Parse User Prompt:** Based on the user's input (text, file, or URL), generate the HTML for each slide.
2.  **Consult Block Reference:** You MUST consult `/home/ubuntu/skills/lingodeck-presenter/references/BLOCK_REFERENCE.md` to correctly map the user's requests to the available HTML slide layouts and content blocks.
3.  **Write to Temporary File:** Save the generated slide content—**containing ONLY the `<section class="slide ...">...</section>` blocks**—to a temporary file at `/home/ubuntu/lingodeck/slides_content.html`.

### Phase 3: Pipeline Execution

1.  **Run Main Script:** Execute the main pipeline script, providing the path to the slides content, the user's chosen style preset, a title for the presentation, and the final output path.

    ```bash
    python3 /home/ubuntu/skills/lingodeck-presenter/scripts/run_main.py \
        --slides  /home/ubuntu/lingodeck/slides_content.html \
        --preset  [dark|light|corporate] \
        --title   "User-Provided Title" \
        --output  /home/ubuntu/lingodeck/presentation.html
    ```

2.  **Analyze Result:** The script will automatically run `generate.py` and `validate.py`. It will exit with code `0` on success, or a non-zero code on failure.

### Phase 4: Delivery & Troubleshooting

*   **On Success (Exit Code 0):** The script will print the path to the final `presentation.html` file. Inform the user that the file has been created and is ready for viewing and PDF export. Attach the final file to the message.

*   **On Failure (Exit Code > 0):**
    1.  **Read Error Output:** Carefully read the error messages printed by the script.
    2.  **Consult Troubleshooting Guide:** Open and read `/home/ubuntu/skills/lingodeck-presenter/references/TROUBLESHOOTING.md`.
    3.  **Attempt to Fix:** Based on the error and the guide, attempt to fix the content in `/home/ubuntu/lingodeck/slides_content.html`.
    4.  **Retry Pipeline:** Re-run the `run_main.py` script from Phase 3.
    5.  **Ask for Help:** If the pipeline fails a second time, explain the specific error to the user and ask for clarification or modification of the problematic slide content.
