# Writing & Figure Guide

Adapted from Zhuang Liu Lab's [Writing Guide](https://github.com/zlab-princeton-internal/writing-guide) and [Figure & Table Guide](https://github.com/zlab-princeton-internal/figure-guide).

---

## 1. Writing & Narrative

- **Write for the reader, not yourself:** Make core claims and evidence effortless to parse. Do not introduce new terminology unless strictly necessary.
- **Explicit contributions:** State the most significant contributions concisely in 2–3 sentences in both the Abstract and Introduction, and reinforce them throughout.
- **No overclaiming:** Prefer smaller, rigorously bounded claims over exaggerated ones. Add appropriate scope conditions to conclusions.
- **Paragraph discipline:** Keep paragraphs to **5–8 lines** (max ~9 lines). Each paragraph should make a single point that a reader can summarize in one short sentence. Merge paragraphs shorter than 3 lines.
- **Abstract length:** Keep abstracts concise (**15–17 lines max** in single-column format).
- **Section structure:**
  - Place **Related Work before the Conclusion** by default to preserve the motivation → method narrative flow (unless background is strictly required earlier).
  - Keep **method-level details out of the Introduction** (save hyperparameters, data versions, and tool specifics for the Method section).
  - Use **specific, engaging section titles** (1–4 words max; question-form titles work well for analysis sections, e.g., *"Where Is the Signal?"* instead of *"Analysis"*).
  - Avoid subsubsections and **never have a section with only one subsection**.
  - **Show failure cases** (in the main body or appendix) to make empirical work more credible.
  - **Conclusion must go beyond the abstract:** Add implications, interpretation, and forward-looking discussion rather than paraphrasing the abstract.
  - Avoid "widows" (a single line of text spilling onto the next page).

## 2. Citations & Formatting

- **`\citep` vs `\citet`:** If removing the citation leaves the sentence grammatically complete, use `\citep`. If removing it breaks the sentence, use `\citet`.
- **Chronological ordering:** Order multiple citations chronologically (e.g., `A et al., 2023; B et al., 2025`).
- **Clean BibTeX:**
  - Use 4-letter abbreviations for conferences (CVPR, ICML, ICLR, NeurIPS).
  - Remove page/volume clutter.
  - Prefer published venue versions (`@inproceedings`) over arXiv preprints (`@article`).
  - Ensure whitespace between text and citations.

## 3. Figures & Tables

- **Self-contained visuals:** A reader should understand the core claims and conclusions just by scanning key figures, tables, and their captions—without reading the body text.
- **Detailed captions:** Write informative captions below figures and tables (not above). Make captions visually distinct and smaller than body text (`\captionsetup{font=footnotesize}`).
- **Typography:**
  - Use **Arial or Helvetica** for all text in figures (never serif fonts like Times New Roman).
  - Size axis labels, ticks, titles, and legends close to or slightly larger than the caption size—check at 100% zoom in the compiled PDF.
  - **Do not bold text** in diagrams or flowcharts (at most bold a few specific emphasis words).
- **Vector format & cropping:**
  - Always export plots and diagrams as **vector PDF** (never raster PNG/JPG).
  - Crop all surrounding whitespace (`plt.savefig(..., bbox_inches='tight')` in matplotlib, or `chrome --headless --print-to-pdf` + `pdfcrop` for HTML diagrams).
- **Visual style:**
  - Default to **pure black** text, thin black box borders, and thin sharp black arrows (avoid gray borders/arrows or "webpage aesthetics").
  - Fit text cleanly inside boxes without excessive padding; keep arrows short.
  - Use **side-by-side comparisons** (baseline vs. proposed) and **colored background blocks** instead of dividing lines.
  - **Remove all vertical lines in tables.**
  - When designing diagrams in HTML/CSS, prototype 3–4 layout options side-by-side before committing.
- **Concrete examples:** For data-centric or generative work, always show concrete dataset samples, outputs, or screenshots alongside aggregate metrics.
