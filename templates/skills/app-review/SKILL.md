---
name: app-review
description: Review a web app before it ships. Use when asked for a review, an audit, or whether something is ready.
---

# Review a web app before it ships

Read first, fix later. Log every finding before you change anything, or the review stops at the first few bugs.

## 1. Read what you judge
- List the files you read and their line counts. Make no claim about a file you did not read.
- Include templates, scripts, styles and migrations, not only the Python.

## 2. Trace every form, screen to database and back
For each form, write the trace:
- Fields the page sends, including hidden ones
- Fields the handler reads
- Columns the database insert or update writes
- What the page shows after saving
A column that exists in the table but is not sent on save is a data-loss bug.

## 3. Check list, new and edit screens separately
- List: do the columns match the table?
- New: can the user enter every field the table needs?
- Edit: does it load every saved value, and does saving keep the fields the user did not touch?

## 4. Walk each screen as each kind of user
Name the kinds of user (for example admin, manager, viewer). For each screen ask: can this person finish their job here, are the numbers they see right, and can they see or change anything they should not, including by editing the web address?

## 5. Check every query against the real table
- Every column it names exists (read the schema or migrations).
- Joins use IDs, not names, and do not multiply rows.
- Totals add up what you think they add up; empty values are handled.
- It filters to the right user or company.

## 6. Report
One line per finding: where (file and line), the concrete case that shows it (the input and the wrong result), and how bad it is. A finding without a concrete case is a guess: check it or drop it. If an area is clean, say what you checked.

## 7. Confirm each fix with real data
Show the before and after numbers or rows. If you cannot reach the data, say so instead of saying it works.
