# Hospital Front Office Course – Project Standards

## Objective
Create a beginner-friendly, job-oriented textbook course for entry-level hospital reception and front-office roles. Teach administrative duties in a clear sequence and prepare learners for interviews and supervised workplace induction.

## Teaching standards

1. Use simple, clear English and define unfamiliar terms.
2. Explain basic ideas before workflows and edge cases.
3. Use realistic but fictional examples.
4. Include step-by-step demonstrations and dialogue.
5. Use tables, checklists and diagrams when they improve understanding.
6. Distinguish general practice from hospital-specific policy.
7. Explain role boundaries and escalation points.
8. Never suggest that a receptionist diagnoses, triages, prescribes, interprets reports or makes clinical decisions.
9. Include practice, interview questions and a knowledge check.
10. Do not claim practical mastery based only on reading.

## Standard chapter structure

As appropriate, include introduction, learning objectives, prerequisite knowledge, key terms, detailed explanations, workflow, sample documents, realistic scenarios, communication practice, common mistakes, summary, exercises, knowledge check and interview practice.

## Canonical Markdown and generated PDFs

- Full chapter Markdown under `content/chapters/` is the source of truth.
- Name each chapter using a two-digit chapter number followed by a lowercase, hyphen-separated slug derived from the actual chapter heading (for example, `01-introduction-to-hospitals-and-their-departments.md`). Use the identical base name for the matching PDF.
- Rebuild PDFs from the exact Markdown source and local images; do not hand-rewrite or shorten the PDF.
- Include reciprocal links from the chapter to its PDF and from the chapter index to both.
- Inspect rendered PDFs visually; a successful automated build is not proof of visual quality.

## Images

- Store original diagrams in `content/chapters/images/`.
- Prefer editable SVG for workflows, department maps and other diagrams.
- Embed relative paths with meaningful alternative text.
- Do not rely on external URLs as the only copy of a required visual.
- Verify every image path after moving a chapter.

## Tests and answer keys

- Convert interactive chat quizzes into ordinary Markdown question sets.
- Keep chapter tests in `content/assessments/chapter-tests/`.
- Keep answers and explanations separately in `content/assessments/answer-keys/`.
- State purpose, question count, time limit, marks and scoring method.
- Verify every answer and explanation before marking an assessment Verified.

## Healthcare safety boundaries

Reception staff must not diagnose, triage, prescribe, interpret medical results, give medicine or fasting instructions, determine MRI eligibility, approve insurance, make clinical bed decisions or delay emergency treatment for routine formalities. Direct clinical and policy questions to authorised staff. Protect personal and health information according to employer policy and applicable law.
