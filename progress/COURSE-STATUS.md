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
- [x] Chapters 06–15 and 21–31 and their existing chapter content remain unchanged by Batch 01.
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


## Batch 04 - Chapters 16-20

**Branch:** `batch-04-chapters-16-20`  
**Range:** Chapters 16-20  
**Status:** Reviewed and verified; published on the feature branch, awaiting pull-request review. Expanded lesson manuscripts were transferred from the detailed lessons developed in the conversation. Eleven original SVG illustrations are embedded locally across the five chapters. Five learner tests (50 MCQs total) and five separate explained answer keys are published.

| Chapter | Canonical Markdown | Assessment |
|---|---|---|
| 16 | `16-patient-guidance-and-department-coordination.md` | 10-question test and separate explained key |
| 17 | `17-professional-communication-skills.md` | 10-question test and separate explained key |
| 18 | `18-english-for-hospital-receptionists.md` | 10-question test and separate explained key |
| 19 | `19-telephone-etiquette-and-call-management.md` | 10-question test and separate explained key |
| 20 | `20-handling-difficult-patients-and-their-attendants.md` | 10-question test and separate explained key |

- Complete chapter Markdown replaces the previous short draft summaries; previous short summaries were not used as substitutes.
- Eleven original SVG files (2, 3, 2, 2 and 2 respectively) are embedded in the five chapter Markdown files. Each SVG includes a `viewBox`, `<title>` and `<desc>`.
- Legacy `chapter-16` through `chapter-20` chapter, PDF, test and answer-key paths are replaced by heading-based filenames.
- Matching PDFs were generated from canonical Markdown by `tools/build_chapter_pdfs.py` in GitHub Actions run `50509449657` (run 21), which completed successfully.
- All 42 rendered pages were included in the page-preview artifact and reviewed through the five contact sheets; full-size diagram-bearing pages were also inspected. Diagrams are visible and text/tables appear readable, with no clipping or missing illustrations observed.
- PDF page counts: Chapter 16 – 8; Chapter 17 – 9; Chapter 18 – 9; Chapter 19 – 9; Chapter 20 – 7 (42 pages total).
- Each Chapter 16–20 test has 10 MCQs with four options; each separate answer key contains 10 explanations. All 50 test/answer mappings and explanations were checked against the corresponding lesson content.
- The five chapter manuscripts are approximately 2,425, 2,151, 2,503, 2,259 and 2,263 words respectively (excluding PDF output and navigation indexes).
- The batch branch is not merged into `main`; pull-request review is separate.
