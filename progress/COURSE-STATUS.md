# Course Status

**Repository:** AshfaqAIML/Hospital-Front-Office-Executive  
**Reader entry point:** `README.md`  
**Canonical chapter folder:** `content/chapters/`  
**Numbered chapters:** 31 (30 core lessons plus one diagnostic-tests reference chapter)

## Imported content

- [x] 31 Markdown chapter files assembled from the course materials available in the conversation and the earlier package.
- [x] Four original SVG diagrams stored in `content/chapters/images/` and embedded in relevant chapters.
- [x] 31 generated PDF reading copies stored beside their Markdown sources.
- [x] Chapter index, subject index, root navigation and master project guide included.
- [x] 31 separate chapter-end tests (five MCQs each) and 31 explained answer keys created.
- [ ] Expand condensed chapters to match the full detailed lesson material taught in chat; compare each source against the available lesson context.
- [ ] Independently audit all 155 question stems, options and keyed explanations before marking the assessment bank Verified.
- [ ] Render and visually inspect every PDF, checking tables, fonts, page breaks, margins and embedded diagrams.
- [ ] Verify all relative Markdown and PDF links on the remote GitHub branch after publication.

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

Do not equate file existence or PDF generation with content verification, formal certification or learner mastery.
