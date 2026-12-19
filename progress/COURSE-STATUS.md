# Course Status

**Repository:** AshfaqAIML/Hospital-Front-Office-Executive  
**Reader entry point:** `README.md`  
**Canonical chapter folder:** `content/chapters/`  
**Numbered chapters:** 31 (30 core lessons plus one diagnostic-tests reference chapter)

## Batch 02 – Chapters 05–10

The requested Batch 02 range is Chapters 05–10 (six chapters). The standard five-chapter batch table would normally assign Batch 02 to Chapters 06–10; this execution follows the explicit 05–10 range requested for this transfer.

**Branch:** `batch-02-chapters-05-10`

| Chapter | Canonical Markdown | Illustrations | Learner test | Separate answer key | Content status |
|---|---|---:|---|---|---|
| 05 – Professional Behaviour, Ethics and Patient Confidentiality | `05-professional-behaviour-ethics-and-patient-confidentiality.md` | 2 | 8 MCQs + short-answer practice | Separate explained key | Reviewed |
| 06 – Computer Fundamentals for Hospital Receptionists | `06-computer-fundamentals-for-hospital-receptionists.md` | 3 | 10 MCQs | Separate explained key | Reviewed |
| 07 – Microsoft Word: Documents and Forms | `07-microsoft-word-documents-and-forms.md` | 3 | 10 MCQs | Separate explained key | Reviewed |
| 08 – Microsoft Excel: Patient Records and Data Entry | `08-microsoft-excel-patient-records-and-data-entry.md` | 3 | 10 MCQs | Separate explained key | Reviewed |
| 09 – Email, Internet, Printing and Scanning | `09-email-internet-printing-and-scanning.md` | 4 | 10 MCQs | Separate explained key | Reviewed |
| 10 – Data Accuracy and Digital Record Management | `10-data-accuracy-and-digital-record-management.md` | 3 | 10 MCQs | Separate explained key | Reviewed |

The manuscripts were transferred from the detailed lessons already taught in the conversation and retain their teaching explanations, examples, practice tasks, scenarios, communication practice, interview questions and knowledge checks. Local SVG diagrams are embedded in their relevant Markdown sections.

## Imported content outside this batch

- [x] 31 initial Markdown chapter files assembled from course materials available in the conversation and earlier package.
- [x] Four original SVG diagrams from the initial repository import.
- [x] Initial PDFs, chapter index and subject navigation.
- [x] Initial five-question tests and separate answer keys.
- [ ] Expand remaining chapters outside 05–10 against their full conversation lessons.
- [ ] Independently audit assessments outside this batch.

## Build and publication

- PDF builder: `tools/build_chapter_pdfs.py`.
- Dependencies: `tools/requirements-pdf.txt`.
- Workflow: `.github/workflows/build-chapter-pdfs.yml`.
- Markdown is canonical; PDFs are generated outputs.
- The builder supports both legacy `chapter-NN.md` files and heading-based `NN-slug.md` files.
- A successful build does not replace visual inspection of rendered pages.

## Quality status

- Chapter manuscripts 05–10: **Reviewed** against the detailed lessons available in the conversation; each is independently readable and contains explanations, examples, practical tasks, scenarios, communication practice, interview practice and knowledge checks.
- SVG source files: 18 new original SVGs are embedded in the relevant Markdown sections. Each includes a `viewBox`, `title` and `desc`; images are local and do not depend on external resources.
- Tests and separate answer keys: separate learner tests and explained keys are present for all six chapters. The answer mappings were checked against the chapter topics; they remain educational drafts and are not externally accredited assessments.
- PDFs: final GitHub Actions build completed successfully (run [50508306183](https://github.com/AshfaqAIML/Hospital-Front-Office-Executive/actions/runs/50508306183)). All six PDFs were generated from their matching Markdown sources, downloaded from the workflow artifact, rendered and visually inspected. Final page counts: Chapter 05 – 7; Chapter 06 – 8; Chapter 07 – 8; Chapter 08 – 8; Chapter 09 – 10; Chapter 10 – 9 (50 pages total). Illustrations, tables and text were visible; the Chapter 08 resource links were compacted to remove a nearly blank final page.
- Internal links: chapter library, subject index and assessment index now use the heading-based filenames. The old Chapter 05–10 filenames were removed from the branch, and no stale references to those legacy paths remained in the checked indexes.
- Automated build verifies PDF generation, not formal certification. Course content is introductory administrative training; it does not certify clinical competence or legal compliance.

## Publication labels

- **Planned:** outline only.
- **Drafted:** prose or assessment file exists but needs review.
- **Reviewed:** teaching explanations, examples, diagrams and structure have been checked.
- **Verified:** content, safety boundaries, answer keys, links and rendered output have been checked as applicable.
- **Published:** confirmed on the remote branch.

Do not equate file existence or PDF generation with content verification, formal certification or learner mastery.

## Healthcare safety

Front-office learners must not diagnose, triage, prescribe, interpret results, decide clinical priority, determine ICU or bed suitability, alter clinical records or independently approve insurance claims. Emergency care must not be delayed for routine registration, payment or insurance steps. Direct clinical and policy questions to authorised staff. Protect personal and health information according to employer policy and applicable law.
