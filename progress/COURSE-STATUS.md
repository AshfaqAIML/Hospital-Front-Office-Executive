# Course Status

**Repository:** AshfaqAIML/Hospital-Front-Office-Executive  
**Reader entry point:** `README.md`  
**Canonical chapter folder:** `content/chapters/`  
**Numbered chapters:** 31 (30 core lessons plus one diagnostic-tests reference chapter)

## Batch 01 – Chapters 01–05

- [x] Five expanded chapter manuscripts with title-based filenames.
- [x] Original local SVG illustrations embedded in Markdown.
- [x] Matching PDFs generated and 46 pages rendered and visually reviewed.
- [x] Five learner tests and five separate explained answer keys (40 questions).
- [x] Indexes and relative links updated.
- [x] Batch 01 merged to `main` through PR #1.

## Batch 02 – Chapters 06–10

- [x] Existing chapter drafts, PDFs, tests and answer keys retained.
- [ ] Expanded title-based manuscript transfer and full visual review remain outside the scope of Batch 03.

## Batch 03 – Chapters 11–15

- [x] Full expanded manuscripts transferred from the detailed lessons developed in the conversation.
- [x] Title-based Markdown filenames created for all five chapters.
- [x] Sixteen original SVG illustrations embedded in the five Markdown manuscripts.
- [x] Ten-question learner-facing test created for each chapter (50 questions total).
- [x] Separate teacher answer key with explanations created for each chapter.
- [x] Chapter, subject, assessment and image indexes updated.
- [ ] Matching PDFs and all 47 rendered pages must be generated and checked on the remote branch before the batch is marked Verified.
- [ ] Pull request review and merge are pending; this batch must not be merged automatically.

## Build and publication

- Batch 03 branch: `batch-03-chapters-11-15`.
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

Do not equate successful publication with formal certification or learner mastery. Only report Batch 03 as Verified after the remote Markdown, assessments, PDFs, images and links are checked. No merge into `main` is authorised by this batch task.
