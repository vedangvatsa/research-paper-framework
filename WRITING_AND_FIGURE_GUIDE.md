# Writing & Figure Guide

Adapted from Zhuang Liu Lab's [Writing Guide](https://github.com/zlab-princeton-internal/writing-guide) and [Figure & Table Guide](https://github.com/zlab-princeton-internal/figure-guide). Apply alongside [RESEARCH_METHODOLOGY.md](RESEARCH_METHODOLOGY.md), which takes precedence if a style rule would distort scientific meaning.

---

## 1. Focus, Structure & Flow

- **Write for the reader, not yourself (G.1):** Make core claims and evidence effortless to parse. Do not introduce new terminology unless strictly necessary.
- **Explicit contributions (G.2):** State the most significant contributions concisely in 2 to 3 sentences in both the abstract and introduction, and reinforce them throughout.
- **Evidence supports core claims (G.3):** Focus most experiments and analyses on supporting the central claims rather than unrelated side phenomena.
- **No overclaiming (G.4):** Prefer smaller, rigorously bounded claims over exaggerated ones. Add appropriate scope conditions to conclusions.
- **Paragraph discipline (S.2):** Keep paragraphs to **5 to 8 lines** (max ~9 lines). Each paragraph should make a single point that a reader can summarize in one short sentence. Merge paragraphs shorter than 3 lines.
- **Abstract length (S.3):** Keep abstracts concise (**15 to 17 lines max** in single-column format).
- **Section titles (S.4, S.7):** Keep section and subsection titles short (**1 to 4 words**) and specific or engaging (question-form titles work well for analysis sections, e.g., *"Where Is the Signal?"* instead of *"Analysis"*). Avoid subsubsections and **never have a section with only one subsection (S.11)**.
- **Related Work placement (S.1, C.7):** Place **Related Work before the Conclusion** by default to preserve the motivation → method narrative flow. Keep it concise (**2 to 4 paragraphs**, 6 to 8 lines each), using `\paragraph{}` topic titles rather than subsections (C.2).
- **No method details in Introduction (S.6):** Save hyperparameters, data versions, and tool specifics for the Methods section.
- **Show failure cases (S.10):** Include failure cases in the main body or appendix to strengthen credibility.
- **Conclusion beyond abstract (S.8):** Add implications, interpretation, and forward-looking discussion rather than paraphrasing the abstract.
- **Widows and trailing lines (S.9, SUB.2):** Avoid single lines spilling onto the next page, and trim paragraphs that end with 1 to 3 orphan words.

## 2. Citations & References

- **`\citep` vs `\citet` (C.1):** If removing the citation leaves the sentence grammatically complete, use `\citep`. If removing it breaks the sentence, use `\citet`. Order multiple citations chronologically. (If a venue mandates numeric `[1]` citations, keep numeric style consistently.)
- **Clean bibliography (C.4):** Use 4-letter conference abbreviations (CVPR, ICML, ICLR, NeurIPS), remove page/volume clutter unless required by the venue, prefer published venue versions (`@inproceedings`) over arXiv preprints, and leave whitespace before citations (C.6).
- **Link colors (C.5):** Use soft colors for links, e.g., `#0071BC` for citations (`citecolor`) and `#ED1C24` or muted blue for internal links (`linkcolor`), never harsh green/pink.
- **Coverage & verification (C.10–C.13):** Check for duplicates, cite the exact right paper, and verify every entry exists with exact authors, title, and year. For full ML conference submissions, expand literature coverage substantially (C.10 targets 60+ refs), but never fabricate or pad citations.

## 3. Language, Numbers & Consistency

- **Tight, plain prose (L.1–L.3):** Cut filler words, avoid AI-sounding clichés (e.g., *delve*), mix short and long sentences, and avoid overusing *which*, *that*, *and*, or trailing *-ing* clauses.
- **Tense & tone (L.4–L.5):** Keep consistent simple present tense in each section (past tense optional in Related Work). Avoid self-praising words (*novel*, *critical*, *great*).
- **Formatting restraint (L.6–L.7, L.9):** Avoid unnecessary bolding and capitalization (do not capitalize after `:` or `-` unnecessarily). Avoid contractions (*isn't* → *is not*, *don't* → *do not*). Keep dashes (`---`, `--`, `-`) minimal across prose.
- **No uncited consensus claims (L.10):** Do not write *"commonly assumed"* or *"widely believed"* without a citation.
- **Numeric precision (N.1–N.2):** Report percentages to **1 decimal place** (e.g., `81.2%`, not `81.23%`) unless higher precision is required. Keep math vs. non-math number formatting consistent.
- **Abbreviations & consistency (T.1–T.3):** Define abbreviations on first use, keep `e.g.`/`i.e.` style consistent, use one dash convention, and spell model names identically throughout.

## 4. Appendix & Project Hygiene

- **Appendix quality (AP.1–AP.7, SUB.4, A.8):** Apply the same writing and layout standards to the appendix. Never leave a section/subsection as a plot or table with zero prose. Avoid a single small figure with huge whitespace. Add a table of contents if the appendix exceeds 5 pages. Avoid `\newpage` if it leaves the previous page more than half empty. On arXiv, label the appendix `\section*{\Large Appendix}` rather than *"supplementary materials"*.
- **Repository hygiene (P.3–P.6):** Prefer a single active `.tex` file (e.g., `main.tex`), remove outdated/unused figures and draft files before submitting, and strip comments from LaTeX sources before public arXiv upload (A.6).

## 5. Figures & Tables

- **Self-contained visuals:** A reader should grasp core claims just by scanning key figures, tables, and captions without reading body text. Reference every figure and table at least once in the text.
- **Captions:** Write informative captions **below** figures and tables (not above). Make them visually smaller and distinct from body text (`\captionsetup{font=footnotesize}`). Re-proofread all captions after edits (SUB.1).
- **Typography:** Use **Arial or Helvetica** in all figures (never serif fonts like Times New Roman). Keep axis labels, ticks, titles, and legends close to or slightly larger than caption size (check at 100% zoom). Do not bold entire categories of text in diagrams or flowcharts.
- **Vector PDF & tight crop:** Export all plots and diagrams as **vector PDF** (never raster PNG/JPG). Crop whitespace (`bbox_inches='tight'` in matplotlib; `chrome --headless --print-to-pdf` + `pdfcrop` for HTML diagrams).
- **Layout & page rhythm:**
  - **Never have two consecutive pages without a figure or table.**
  - Interleave figures and tables, and keep each figure within half a page of its first reference.
  - Make key figures full width; avoid narrow/sparse figures stranded at the top of a page.
  - Keep side-by-side subfigures symmetrically spaced and vertically aligned.
- **Plot styling (matplotlib):**
  - Use a **landscape rectangle** for line and scatter plots.
  - Use **sharp rectangle bars** (no rounded corners) and **faint dashed background grids**.
  - Set **round integer axis ticks** manually (never auto decimals like `30.3`, `71.1`).
  - Use an intentional palette (recommended: `#483e8c`, `#1b76d2`, `#dc8969`) and carefully chosen heatmap palettes (e.g., perceptually clear multi-stop scales rather than pale single-hue fills).
  - For diagrams: pure black text, thin black borders, thin sharp black arrows, text fitting boxes, colored background blocks instead of dividing lines.
- **Tables:** **Remove all vertical lines** (`booktabs` horizontal rules only).
- **Concrete examples & code:** Show concrete samples/outputs for data-centric work, and prototype 3 to 4 layout options when building HTML diagrams. Keep matplotlib/HTML source scripts alongside the PDF.
