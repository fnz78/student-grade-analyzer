# Student Grade Analyzer

 
A menu-driven Python program that records student marks and reports total,
average, percentage, grade and pass/fail status.
 
## Features
- Marks entry with input validation
- Individual report card and class list
- Class summary: pass rate, class average, highest and lowest
- Rejects invalid input and duplicate roll numbers
- Up to 100 students; all tied toppers are shown
 
## Grading rules
| Percentage | Grade |
|------------|-------|
| 90 - 100   | A+    |
| 80 - 89.99 | A     |
| 70 - 79.99 | B     |
| 60 - 69.99 | C     |
| 50 - 59.99 | D     |
| 40 - 49.99 | E     |
 
A student needs at least 40 in every subject to pass. Otherwise the grade is F.
 
## How to run
    python grade_analyzer.py
 
Or open Student_Grade_Analyzer.ipynb in Google Colab and choose
Runtime > Run all.
 
## Tests
    python test_grade_analyzer.py
 
## Concepts used
Variables, data types, conditionals, loops, functions, lists, dictionaries,
exception handling.

 ## Sample output
```
Roll        Name               Total  Percent  Grade  Result
------------------------------------------------------------
1           abhi              346.00    69.20      C    PASS
2           adihya            345.00    69.00      C    PASS
3           arun              373.00    74.60      B    PASS
```

## Author
fnz78
