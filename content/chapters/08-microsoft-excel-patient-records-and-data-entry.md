# Chapter 08: Microsoft Excel – Patient Records and Data Entry

**Course:** Hospital Front Office Executive – Complete Training Course  
**Module:** Computer & Office Skills  
**Audience:** Entry-level hospital reception and front-office learners  
**Level:** Beginner  
**Estimated study time:** 90 minutes

> **Scope and safety:** Excel exercises in this chapter use fictional data. Do not create an unofficial spreadsheet database of real patients. Use the hospital's designated HMIS for official patient records and Excel only for approved training or administrative reporting.

## 1. Lesson introduction

Microsoft Excel is spreadsheet software used to enter, organise, calculate, search and analyse information arranged in rows and columns.

In a hospital office, Excel may be used for approved appointment lists, duty schedules, administrative summaries, stock or task trackers and other non-clinical reporting. Many hospitals use specialised Hospital Management Information Systems (HMIS) as the official source of patient records.

This chapter teaches the core Excel skills expected of a beginner: entering data accurately, formatting tables, sorting and filtering, using basic formulas, applying simple validation and preparing a sheet for printing.

## 2. Learning objectives

By the end of this chapter, you should be able to:

- Explain workbooks, worksheets, rows, columns, cells and ranges.
- Enter, edit and format tabular information.
- Create an Excel Table.
- Sort and filter a register.
- Use SUM, AVERAGE, COUNT, COUNTA, COUNTIF and IF.
- Create a dropdown with Data Validation.
- Find a record and freeze the heading row.
- Prepare a simple summary and print preview.
- Recognise the limits of using Excel for patient information.

## 3. What is Microsoft Excel?

Excel is a spreadsheet application. A spreadsheet is a digital grid that organises information into rows and columns. It can also calculate totals, counts and other results.

Example of a small fictional administrative list:

| Visit ID | Patient label | Department | Visit type |
|---|---|---|---|
| V001 | Patient A | Medicine | New |
| V002 | Patient B | Cardiology | Returning |
| V003 | Patient C | Orthopaedics | New |

These training labels are not actual patient records.

## 4. Understanding the Excel interface

![Excel worksheet showing column letters, row numbers, active cell, formula bar and sheet tabs](images/08-excel-workbook-worksheet-cells.svg)

| Term | Meaning |
|---|---|
| Workbook | The entire Excel file. |
| Worksheet | An individual sheet inside a workbook. |
| Row | A horizontal line of cells, identified by numbers. |
| Column | A vertical line of cells, identified by letters. |
| Cell | One box at the intersection of a row and column. |
| Cell address | A cell location, such as A1 or C5. |
| Range | A group of cells, such as A1:C5. |
| Formula bar | Shows or edits the content of the selected cell. |
| Name Box | Shows the address of the active cell. |
| Ribbon | Contains Excel commands grouped into tabs. |
| Sheet tab | Switches between worksheets. |

A workbook may contain several worksheets. For example, a training workbook could contain one sheet for an OPD register and another for a daily summary.

## 5. Entering and editing data

One row should generally represent one record and one column should represent one field.

Example column headings:

- Visit ID
- Visit date
- Patient label
- Department
- Visit type
- Appointment time
- Status

Click a cell, type the information and press Enter. To edit a cell, select it and type again, or edit its contents in the formula bar.

### Data-entry guidance

- Put clear headings in the first row.
- Do not put several unrelated details in one cell.
- Use one consistent date format.
- Check spelling and numeric values.
- Keep identifiers such as IDs and phone numbers in a text format when leading zeroes must be preserved.
- Do not merge cells in the middle of a data table.
- Do not leave required fields empty.
- Save work regularly.

## 6. Practical demonstration: create a fictional OPD appointment register

Create a blank workbook. Enter these headings in row 1:

| Column | Heading |
|---|---|
| A | Patient ID |
| B | Patient Name |
| C | Age |
| D | Department |
| E | Visit Type |
| F | Appointment Time |

Enter the following fictional practice records:

| Patient ID | Patient Name | Age | Department | Visit Type | Appointment time |
|---|---|---:|---|---|---|
| P001 | Aamir Ahmad | 35 | Cardiology | New | 10:00 AM |
| P002 | Sara Khan | 28 | Dermatology | Returning | 10:30 AM |
| P003 | Imran Dar | 42 | Orthopaedics | New | 11:00 AM |
| P004 | Ayesha Ali | 31 | General Medicine | Returning | 11:30 AM |
| P005 | Bilal Ahmad | 50 | Cardiology | New | 12:00 PM |

All names, IDs and appointments are fictional.

### Format the worksheet

1. Select the heading row.
2. Apply bold formatting.
3. Centre the headings if that improves readability.
4. Apply a restrained heading fill.
5. Adjust column widths.
6. Add suitable borders.
7. Check that no text is hidden.

### Convert the range into an Excel Table

1. Click inside the data.
2. Press Ctrl+T.
3. Confirm that “My table has headers” is selected.
4. Click OK.

An Excel Table adds filter buttons, consistent formatting and automatic expansion when rows are added.

## 7. Sorting and filtering

**Sorting** arranges records in a specified order. For example, names can be sorted A to Z or appointments by time.

To sort:

1. Click inside the table.
2. Open the dropdown in the required heading.
3. Choose the desired sort order.

**Filtering** displays only records that match selected conditions. For example, filter Department to show only Cardiology records.

![Excel table filter dropdown and selected department values](images/08-excel-sort-filter-process.svg)

To filter:

1. Open the filter dropdown in the Department heading.
2. Clear Select All.
3. Select Cardiology.
4. Confirm the filter.

Always sort or filter the complete table. Do not sort one column separately if doing so disconnects names from their corresponding IDs or appointments.

## 8. Basic formulas and functions

A formula tells Excel to calculate something. Formulas begin with an equals sign (=).

### Mathematical operators

| Operator | Meaning | Example |
|---|---|---|
| + | Addition | =A1+B1 |
| - | Subtraction | =A1-B1 |
| * | Multiplication | =A1*B1 |
| / | Division | =A1/B1 |
| ^ | Power | =A1^2 |

### SUM – add values

If amounts are in E2:E5:

`=SUM(E2:E5)`

This returns the total of those cells.

### AVERAGE – calculate the mean

`=AVERAGE(A2:A6)`

This calculates the average of numeric values in the selected range.

### COUNT – count numeric cells

`=COUNT(A2:A6)`

COUNT counts cells containing numbers.

### COUNTA – count non-empty cells

`=COUNTA(A2:A6)`

COUNTA counts non-empty cells, including text.

### COUNTIF – count matching values

If department values are in D2:D6, this formula counts Cardiology rows:

`=COUNTIF(D2:D6,"Cardiology")`

### IF – return a result based on a condition

If C2 contains an age, this example returns Adult when the value is 18 or greater and Minor otherwise:

`=IF(C2>=18,"Adult","Minor")`

This is only a spreadsheet demonstration. Any clinical or administrative classification must follow the applicable policy.

Other useful functions include MAX (largest number) and MIN (smallest number).

## 9. Practical project: daily OPD register and summary

Enter the following fictional records:

| UHID | Patient label | Department | Visit type |
|---|---|---|---|
| H001 | Aamir Ahmad | Cardiology | New |
| H002 | Sara Khan | Dermatology | Returning |
| H003 | Imran Dar | Cardiology | New |
| H004 | Ayesha Ali | Orthopaedics | New |
| H005 | Bilal Ahmad | Cardiology | Returning |
| H006 | Zoya Malik | Dermatology | New |
| H007 | Sameer Shah | Cardiology | New |
| H008 | Farah Jan | Orthopaedics | Returning |

Create another worksheet named Daily Summary and calculate:

- Total records: `=COUNTA(A2:A9)` (if UHIDs are in A2:A9).
- Cardiology records: `=COUNTIF(C2:C9,"Cardiology")`.
- New visits: `=COUNTIF(D2:D9,"New")`.
- Returning visits: `=COUNTIF(D2:D9,"Returning")`.
- Dermatology records: `=COUNTIF(C2:C9,"Dermatology")`.

Expected results are 8 total records, 4 Cardiology, 5 New, 3 Returning and 2 Dermatology. All figures are based on the fictional table above.

## 10. Data Validation: create a dropdown

![Excel data validation dropdown with controlled New and Returning entries](images/08-excel-data-validation-dropdown.svg)

Data Validation can restrict what users enter into a cell. For a practice Visit Type column, you can create a dropdown that contains New and Returning.

1. Select the cells where the dropdown is needed.
2. Open the Data tab.
3. Select Data Validation.
4. Under Allow, choose List.
5. In Source, enter: `New,Returning`.
6. Confirm the dialog.

Using a consistent list avoids differences such as New, new, NEW and First Visit that could affect filtering and counting.

## 11. Finding records and keeping headings visible

To find information, press Ctrl+F and enter the value or label you want to locate.

When a table contains many rows, the column headings may scroll out of view. To keep the first row visible:

1. Open the View tab.
2. Select Freeze Panes.
3. Select Freeze Top Row.

This makes it easier to understand the columns while scrolling.

## 12. Printing an Excel register

Before printing:

1. Open File > Print or press Ctrl+P.
2. Select the correct printer.
3. Check the print preview.
4. Select the paper size required by the organisation.
5. Choose Portrait or Landscape.
6. Adjust scaling so the table remains readable.
7. Set a print area if only part of the sheet is required.
8. Print only when authorised.

Landscape may be useful for a wide table. Do not shrink the text so much that it becomes unreadable.

## 13. Data quality and privacy

Excel can be helpful for practice and approved summaries, but an ordinary spreadsheet is not automatically an authorised patient record.

- Use the designated HMIS as the official source of truth.
- Do not create personal patient databases.
- Store only approved data in approved locations.
- Restrict access to files.
- Do not email or upload patient data through personal accounts.
- Follow the hospital's correction and retention procedures.
- Verify formula results and underlying data.

## 14. Realistic scenarios

### Scenario A: Supervisor asks for the Cardiology count

Use COUNTIF on the approved reporting data and verify that the range covers the complete dataset.

### Scenario B: A patient ID appears twice

Do not delete a row automatically. Verify through the authorised record-management process and escalate suspected duplicates.

### Scenario C: A phone number has a leading zero

Store the number as text if required so Excel does not remove the leading zero.

### Scenario D: Register contains hundreds of rows

Use an Excel Table, filters, Freeze Top Row and Find to locate records more efficiently.

## 15. Common mistakes

| Mistake | Better practice |
|---|---|
| Typing into the wrong column | Check the headings before entry. |
| Sorting only one column | Sort the full table. |
| Inconsistent department names | Use controlled dropdowns where appropriate. |
| Forgetting formulas | Verify totals and save the workbook. |
| Treating repeated IDs as automatic proof of duplicate patients | Investigate using authorised records. |
| Using Excel as an unofficial patient database | Follow HMIS and data-governance rules. |
| Printing unreadable tables | Check page layout and preview. |

## 16. Lesson summary

Excel stores information in workbooks and worksheets made of rows, columns and cells. You learned to create tables, enter and format data, sort and filter, use basic formulas, create dropdown lists, find values, freeze headings and prepare print output. Accuracy and approved data handling are essential.

## 17. Practice exercises

1. Create `Hospital_Reception_Practice.xlsx`.
2. Add a worksheet named OPD Register and enter the eight fictional records from Section 9.
3. Convert the data into an Excel Table.
4. Filter to Cardiology.
5. Sort names alphabetically.
6. Freeze the top row.
7. Add a worksheet named Daily Summary.
8. Use COUNT and COUNTIF or COUNTA to calculate the requested totals.
9. Add a New/Returning dropdown using Data Validation.
10. Check Print Preview without printing real patient data.

## 18. Interview preparation

**Q1. What is Microsoft Excel?**

**Model answer:** Excel is spreadsheet software used to organise, calculate, manage and analyse information in rows and columns.

**Q2. What is the difference between a row and a column?**

**Model answer:** A row runs horizontally and is identified by a number. A column runs vertically and is identified by a letter.

**Q3. What is a cell?**

**Model answer:** A cell is the box formed where a row and column meet. It has an address such as A1.

**Q4. What is the difference between a workbook and worksheet?**

**Model answer:** A workbook is the complete Excel file, and a worksheet is an individual sheet inside it.

**Q5. What does SUM do?**

**Model answer:** SUM adds the numbers in a selected range.

**Q6. What is the difference between sorting and filtering?**

**Model answer:** Sorting arranges information in an order. Filtering displays only the rows that match selected conditions.

**Q7. Why should official patient records not be maintained in personal spreadsheets?**

**Model answer:** The hospital's approved HMIS is the official source of truth and applies access controls, procedures and audit requirements. Personal spreadsheets can create privacy, duplication and accuracy risks.

## 19. Knowledge assessment

1. What is the address of the first cell in a worksheet?
2. What does COUNTIF do?
3. What is the difference between COUNT and COUNTA?
4. Why should a register use one row per record and one column per field?
5. What does filtering do?
6. What does Freeze Top Row do?
7. Why should leading zeroes be preserved in an identifier?
8. Why should reception staff avoid creating unofficial patient databases?

## Chapter resources

- [Chapter PDF](08-microsoft-excel-patient-records-and-data-entry.pdf)
- [Chapter library](README.md)
- [Learner test](../assessments/chapter-tests/08-microsoft-excel-patient-records-and-data-entry-test.md)
- [Separate explained answer key](../assessments/answer-keys/08-microsoft-excel-patient-records-and-data-entry-answer-key.md)

**Content status:** Expanded from the detailed lesson taught in the conversation. Assessment review and rendered-PDF inspection are tracked separately.
