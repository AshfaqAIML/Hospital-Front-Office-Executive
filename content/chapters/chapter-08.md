# Chapter 08: Microsoft Excel: Patient Records and Data Entry

**Course:** Hospital Front Office Executive – Complete Training Course  
**Module:** Computer & Office Skills  
**Audience:** Entry-level hospital reception and front-office learners  
**Edition:** Interview and workplace preparation

> **Scope and safety:** This chapter teaches administrative recognition and workflow. Hospital-specific policies, authorised staff instructions and local law take precedence. Reception staff must not diagnose, triage, prescribe or interpret medical findings.

## Excel terminology
An Excel file is a workbook. A workbook contains worksheets. Rows run horizontally and are numbered; columns run vertically and use letters. A cell is the intersection of a row and column, such as A1. A range is a group of cells.

## Example practice register
| Visit ID | Patient | Department | Visit type | Status |
|---|---|---|---|---|
| V001 | Aamir Ahmad | Medicine | New | Waiting |
| V002 | Sara Khan | Cardiology | Returning | Booked |
| V003 | Imran Dar | Orthopaedics | New | Completed |

All entries above are fictional.

## Data entry and formatting
Use one row per record and one column per field. Put headings in the first row. Avoid merged cells in data tables. Use consistent date formats and preserve leading zeroes in IDs or phone numbers by storing them as text where appropriate.

## Sorting and filtering
Sort can order records by date, name or department. Filter displays rows matching selected criteria. Freeze Top Row keeps headings visible while scrolling. Find helps locate a value.

## Common formulas
- `=SUM(E2:E10)` adds values.
- `=AVERAGE(E2:E10)` calculates an average.
- `=COUNT(E2:E10)` counts numeric cells.
- `=COUNTA(A2:A10)` counts non-empty cells.
- `=COUNTIF(D2:D10,"New")` counts matching values.
- `=IF(E2="Paid","Complete","Pending")` returns a conditional label.

## Data quality and privacy
Do not treat a personal spreadsheet as an authorised medical record. Use Excel for training or approved administrative reporting only. The hospital's designated HMIS is normally the source of truth. Protect files and restrict access.

## Practical exercise
Create a fictional OPD register with Visit ID, date, patient name, department, visit type and status. Apply filters, freeze the heading row and use COUNTIF to count new visits.

## Knowledge check
1. What is the address of the first cell in a worksheet?
2. What does COUNTIF do?
3. Why should reception staff not create unofficial duplicate patient databases?

## Interview practice
**Q: What Excel features are useful in reception work?**

**Model answer:** Data entry, tables, sorting, filtering, finding records, basic formulas and preparing authorised summary reports.



---

## Chapter resources

- [Chapter PDF](chapter-08.pdf)
- [All chapters](README.md)
- [Assessment index](../assessments/README.md)
- [Chapter-end test](../assessments/chapter-tests/chapter-08-test.md)
- [Explained answer key](../assessments/answer-keys/chapter-08-answer-key.md)
