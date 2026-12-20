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

## Batch 02 – Chapters 05–10

The requested Batch 02 range is Chapters 05–10 (six chapters). The standard five-chapter batch table would normally assign Batch 02 to Chapters 06–10; this execution follows the explicit 05–10 range requested for this transfer.

**Branch:** `batch-02-chapters-05-10` (merged to `main` through PR #2)

| Chapter | Canonical Markdown | Illustrations | Learner test | Separate answer key | Content status |
|---|---|---:|---|---|---|
| 05 – Professional Behaviour, Ethics and Patient Confidentiality | `05-professional-behaviour-ethics-and-patient-confidentiality.md` | 2 | 8 MCQs + short-answer practice | Separate explained key | Reviewed |
| 06 – Computer Fundamentals for Hospital Receptionists | `06-computer-fundamentals-for-hospital-receptionists.md` | 3 | 10 MCQs | Separate explained key | Reviewed |
| 07 – Microsoft Word: Documents and Forms | `07-microsoft-word-documents-and-forms.md` | 3 | 10 MCQs | Separate explained key | Reviewed |
| 08 – Microsoft Excel: Patient Records and Data Entry | `08-microsoft-excel-patient-records-and-data-entry.md` | 3 | 10 MCQs | Separate explained key | Reviewed |
| 09 – Email, Internet, Printing and Scanning | `09-email-internet-printing-and-scanning.md` | 4 | 10 MCQs | Separate explained key | Reviewed |
| 10 – Data Accuracy and Digital Record Management | `10-data-accuracy-and-digital-record-management.md` | 3 | 10 MCQs | Separate explained key | Reviewed |

The manuscripts retain their teaching explanations, examples, practice tasks, scenarios, communication practice, interview questions and knowledge checks. Local SVG diagrams are embedded in their relevant Markdown sections.

## Batch 03 – Chapters 11–15

**Branch:** `batch-03-chapters-11-15`  
**Status:** Merged to `main` through PR #6.

- [x] Full expanded manuscripts transferred from the detailed lessons developed in the conversation.
- [x] Title-based Markdown filenames created for all five chapters.
- [x] Sixteen original SVG diagrams embedded in the corresponding Markdown manuscripts (4 + 3 + 3 + 3 + 3).
- [x] Matching PDFs generated from the Markdown sources and committed beside them.
- [x] All five PDFs rendered and visually inspected: 48 pages total (Chapters 11–15: 9, 8, 10, 10 and 11 pages).
- [x] SVG illustrations visible in the corresponding PDF pages; no missing-image placeholders observed.
- [x] Ten-question learner-facing test created for each chapter (50 questions total).
- [x] Separate teacher answer key with explanations created for each chapter.
- [x] Chapter, subject, assessment and image indexes updated.
- [x] Old generic Chapter 11–15 Markdown, PDF, test and answer-key paths removed on the batch branch.
- [x] GitHub Actions PDF generation and preview rendering completed successfully. Workflow runs: [50510236719](https://github.com/AshfaqAIML/Hospital-Front-Office-Executive/actions/runs/50510236719) and [50510452482](https://github.com/AshfaqAIML/Hospital-Front-Office-Executive/actions/runs/50510452482).
- [x] Final Chapter 13 duplicate diagram reference removed and its PDF rebuilt and re-inspected.
- [x] Pull request #6 merged into `main`.

### Manuscript lengths

| Chapter | Title | Approx. words |
|---:|---|---:|
| 11 | Patient Registration: Complete Process | 3,069 |
| 12 | UHID, MRN and Patient Identification | 2,569 |
| 13 | OPD Appointment Scheduling | 2,898 |
| 14 | Doctor Availability and Consultation Management | 2,703 |
| 15 | IPD Admission and Discharge Procedures | 3,133 |

## Batch 04 – Chapters 16–20

**Status:** Merged to `main` through PR #3.

- [x] Five expanded chapter manuscripts, 11 local SVG diagrams, matching PDFs and separate 10-question tests with explained answer keys.
- [x] PDF pages were rendered and reviewed; diagrams and text were checked for legibility.
- [x] Replaced legacy chapter filenames and updated the chapter, subject, assessment and diagram indexes.

## Batch 05 – Chapters 21–25

**Status:** Merged to `main` through PR #4.

- [x] Five expanded chapter manuscripts with local SVG illustrations, matching PDFs and separate chapter tests and answer keys (Chapters 21–29 have 10 questions; Chapter 30 has 12).
- [x] Chapter, subject, assessment and diagram indexes updated to title-based filenames.
- [x] Removed legacy chapter-21 through chapter-25 PDF files when the title-based PDFs replaced them.
- [x] Chapters 01–30 have expanded tests; the complete 31-test course contains 297 questions.

## Batch 06 – Chapters 26–30

**Status:** Integrated on the conflict-resolved PR branch.

- [x] Five expanded chapter manuscripts with local SVG illustrations, matching PDFs and separate learner tests and explained answer keys.
- [x] Updated chapter, subject, and assessment indexes to the title-based filenames.
- [x] Removed legacy chapter-26 through chapter-30 PDF files when the title-based PDFs replaced them.
- [x] Chapter 30 contains 12 questions; the other four batch tests contain 10 each.

## Build and publication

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

Do not equate successful publication with formal certification or learner mastery. Chapters 01–30 are expanded and published on `main`; Chapter 31 retains its earlier draft status.
