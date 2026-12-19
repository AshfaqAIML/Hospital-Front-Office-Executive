# Course Status

**Repository:** AshfaqAIML/Hospital-Front-Office-Executive  
**Reader entry point:** `README.md`  
**Canonical chapter folder:** `content/chapters/`  
**Numbered chapters:** 31 (30 core lessons plus one diagnostic-tests reference chapter)

## Imported content

- [x] Chapters 01–05 expanded from the detailed lessons developed in the conversation and stored under two-digit, chapter-heading-based Markdown filenames.
- [x] 14 original SVG illustrations are embedded in the five chapter manuscripts; all have a `viewBox`, `<title>` and `<desc>`. The four pre-existing repository diagrams are retained.
- [x] Matching title-based PDFs generated beside all five Markdown chapters using the repository PDF builder.
- [x] Final PDF page render and visual review completed: Chapter 01 – 8 pages; Chapter 02 – 10 pages; Chapter 03 – 9 pages; Chapter 04 – 10 pages; Chapter 05 – 9 pages (46 pages total). Diagrams are visible; no clipped content was found in the page review.
- [x] Five learner-facing tests and five separate answer keys created from the chapter knowledge checks (40 questions total: 7, 7, 10, 8 and 8).
- [x] All 40 question stems, answer options, correct-answer mappings and explanations reviewed against the chapter material; every test has a matching answer-key question count.
- [x] Relative image, PDF, test, answer-key and navigation links checked for the five chapters and repository indexes; no unresolved paths remain in the reviewed batch.
- [x] Chapters 06–31 and their existing chapter content remain unchanged by this batch.
- [x] PDF page rendering and visual review completed in GitHub Actions run `50505293293` (46 pages across Chapters 01–05). The selective-build guard passed in run `50506351138`; a docs-only push did not regenerate PDFs.
- [ ] Pull request review and merge are pending; this batch has not been merged into `main`.

## Batch 05 – Chapters 21–25

- [x] Branch created from `main`: `batch-05-chapters-21-25`.
- [x] Existing compact repository drafts and their five-question assessments inspected before transfer.
- [x] Chapters 21–25 expanded from the detailed lessons developed in the conversation; canonical Markdown uses two-digit, chapter-heading-based filenames.
- [x] Ten original SVG illustrations created with accessible titles and descriptions and embedded in the relevant chapter sections.
- [x] Five learner-facing chapter tests expanded to 10 MCQs each; the original question themes were retained and chapter-specific questions added.
- [x] Five separate answer keys created with explanations for all 50 questions.
- [ ] GitHub Actions PDF build and page rendering pending.
- [ ] Final content, link, SVG, assessment and PDF verification pending.
- [ ] Pull request review and merge pending; do not merge automatically.
- **Current state:** Markdown, SVG and assessment transfer drafted on the batch branch. Do not label the batch Verified until PDF and repository QA are complete.

## Build and publication

- Batch 01 branch: `batch-01-chapters-01-05`.
- PDF builder: `tools/build_chapter_pdfs.py`.
- Dependencies: `tools/requirements-pdf.txt`.
- Workflow: `.github/workflows/build-chapter-pdfs.yml`.
- Markdown is the canonical source; PDFs are generated outputs.
- A successful PDF build does not replace page-by-page visual quality assurance.

## Publication labels

- **Planned:** outline only.
- **Drafted:** prose or assessment file exists but needs review.
- **Reviewed:** teaching explanations, examples, diagrams and structure have been checked.
- **Verified:** content, safety boundaries, answer keys, links and rendered output have been checked as applicable.
- **Published:** confirmed on the remote branch.

Do not equate successful publication with formal certification or learner mastery. Batch 01 is reviewed and published on its feature branch; it is not merged into main. Batch 05 is being prepared on its separate feature branch and must remain unmerged pending review.
