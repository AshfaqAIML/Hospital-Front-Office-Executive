# Illustrated Chapter Publishing

## Canonical chapter

Each complete lesson is stored in `content/chapters/` as a Markdown file. The matching PDF sits beside it using the same chapter number, for example `01-introduction-to-hospitals-and-their-departments.md` and `01-introduction-to-hospitals-and-their-departments.pdf`. The Markdown source is authoritative. Rebuild the PDF whenever the Markdown or a local image changes.

## Images

Store editable diagrams in `content/chapters/images/` and embed them in Markdown using relative paths and meaningful alternative text. Prefer SVG for workflow maps, department diagrams and educational illustrations. Do not depend on external URLs as the only copy of an essential visual.

## Tests and answer keys

Convert chat-only quizzes into readable Markdown question sets. Formal chapter tests are kept in `content/assessments/chapter-tests/`; separate explained answer keys are kept in `content/assessments/answer-keys/`. Each test states purpose, time, marks and scoring. Verify answer mappings and explanations independently before marking a test Verified.

## Visual quality assurance

A successful PDF build is not the same as visual verification. Render each PDF and inspect headings, tables, image scaling, page breaks, footers, margins and any missing glyphs. Rebuild after edits and inspect the new output.
