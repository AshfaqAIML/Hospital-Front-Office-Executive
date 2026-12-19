# Publishing this course to GitHub

This package follows the documented conventions inspected in `AshfaqAIML/Station-Master`: canonical Markdown sources, paired generated PDFs, local SVG diagrams, separate assessments and answer keys, a project guide, a status file and an automated PDF workflow.

## Requirements

- Git installed.
- Write access to `AshfaqAIML/Hospital-Front-Office-Executive`.
- Authentication through Git Credential Manager, GitHub CLI or another secure credential helper.

## First push to an empty repository

Extract the archive, open a terminal in the extracted `hospital_course` folder and run:

```bash
git init
git add README.md GITHUB_UPLOAD.md .gitignore .github content docs progress tools
git commit -m "Add hospital front office executive training course"
git branch -M main
git remote add origin https://github.com/AshfaqAIML/Hospital-Front-Office-Executive.git
git push -u origin main
```

If `origin` already exists, use `git remote set-url origin https://github.com/AshfaqAIML/Hospital-Front-Office-Executive.git` instead of `git remote add`. Authenticate using your local credential manager. Do not paste a personal access token into files, scripts, terminal history or public chat.

## Layout

```text
README.md
GITHUB_UPLOAD.md
.github/workflows/build-chapter-pdfs.yml
content/
  chapters/
    README.md
    chapter-01.md ... chapter-31.md
    chapter-01.pdf ... chapter-31.pdf
    images/
  assessments/
    chapter-tests/
    answer-keys/
  subjects/front-office/README.md
docs/
progress/
tools/
```
