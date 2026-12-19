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

Do not equate successful publication with formal certification or learner mastery. Batch 01 is reviewed and published on its feature branch; it is not merged into main.


## Batch 06 – Chapters 26–30

**Branch:** `batch-06-chapters-26-30`  
**Pull request:** [#5 – expanded hospital front-office chapters 26–30](https://github.com/AshfaqAIML/Hospital-Front-Office-Executive/pull/5)  
**Latest branch commit:** `f39278042a92494b9bae260b3c64702c210be26e`  
**Source basis:** Complete Lessons 26–30 taught in the conversation. The repository's previous Chapter 26–30 drafts were concise outlines and were replaced by the expanded teaching manuscripts. Chapter 31 (the additional diagnostic-tests reference chapter) was not changed.

| Chapter | Title | Approx. words | PDF pages | Illustrations | Assessment |
|---:|---|---:|---:|---:|---|
| 26 | Medical Records, Documentation and Confidentiality | 3,213 | 10 | 2 SVGs | 10 MCQs / separate explained key |
| 27 | Practical Exercise: Patient Registration Desk | 2,870 | 9 | 2 SVGs | 10 MCQs / separate explained key |
| 28 | Practical Exercise: Appointments, Billing and Reception Management | 3,026 | 10 | 2 SVGs | 10 MCQs / separate explained key |
| 29 | Full Hospital Reception Simulation | 2,898 | 10 | 2 SVGs | 10 MCQs / separate explained key |
| 30 | Hospital Front Office Interview Preparation and Final Assessment | 3,814 | 11 | 2 SVGs | 12 MCQs / separate explained key |

- [x] Complete chapter manuscripts transferred from the original lessons and expanded as standalone teaching resources; not replaced by repository summaries.
- [x] Ten original SVG diagrams added under `content/chapters/images/` and embedded in the relevant Markdown sections.
- [x] Five learner-facing tests created, with four options per question.
- [x] Five separate teacher answer keys created; question counts and explanations match the tests.
- [x] Chapter, subject, assessment and image indexes updated for heading-based filenames.
- [x] Old generic Chapter 26–30 Markdown, PDF, test and answer-key paths removed.
- [x] Matching PDFs generated from Markdown and present beside the chapter sources.
- [x] PDF page previews rendered and visually inspected: 50 pages across Chapters 26–30. Diagrams are visible; tables and text are readable; no clipping or missing SVGs was observed in the reviewed previews.
- [x] PDF currency examples use `INR` notation to avoid unsupported rupee glyphs in the repository's current PDF font.
- [x] Relative chapter resource links and image references checked; no missing relative targets found.
- [x] GitHub Actions PDF builds completed successfully: [run #37](https://github.com/AshfaqAIML/Hospital-Front-Office-Executive/actions/runs/50509773919), [run #46](https://github.com/AshfaqAIML/Hospital-Front-Office-Executive/actions/runs/50510037247) and [run #48](https://github.com/AshfaqAIML/Hospital-Front-Office-Executive/actions/runs/50510375650).
- [x] Batch committed and pushed to the feature branch; pull request #5 opened against `main`.
- [ ] Pull request review and merge are pending. This batch has not been merged into `main`.

**Publication state:** Chapters 26–30 are published on the Batch 06 feature branch and ready for review. No claim of formal qualification or live-system competency is made. Hospital induction, supervision and authorised procedures remain necessary.
