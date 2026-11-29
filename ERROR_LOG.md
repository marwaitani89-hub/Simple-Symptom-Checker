# Project Error Log - Simple Symptom Checker

## Purpose
This file records issues found while checking the project ZIP and its code. These are code-review and testing findings; they are **not claims that the instructor reported these exact errors**.

## Summary of recorded issues

- **2 issue types** were identified during this review.
- **10 display-formatting occurrences** were found in the uploaded source files and corrected.
- **1 automated test failed** in an earlier development run because decimal ages were accepted by the first age-validation implementation. That issue was corrected.
- **Latest verification:** 16 automated tests passed and 0 failed.

## Issue 1 - New-line formatting in printed headings

**Files and locations in the uploaded ZIP:**

- `patient.py`: lines 144, 171, 179, and 192 (4 occurrences).
- `hospital.py`: lines 12, 25, 26, 45, 49, and 57 (6 occurrences).

**What happened:** The strings used `\\n` (two backslash characters in the Python source) rather than `\n` (the newline escape). Python therefore displayed the characters `\n` in the console instead of starting a new line. This did not stop the program from running, but it made the menu and section headings look untidy.

**Correction:** Replaced the double-escaped form with `\n` in all 10 locations. The headings now start on a new line as intended.

**Count:** 10 occurrences across 2 Python files.

## Issue 2 - Decimal age passed the first validation version

**Location:** `patient.py`, function `validate_age()` (the first age-validation implementation during development).

**What happened:** The first implementation converted the entered age using `int(age)`. A decimal value such as `2.5` could be converted to `2`, so the validation incorrectly accepted it as a whole-number age.

**How it was detected:** During the first automated test run, `test_age_rejects_invalid_values` failed because it expected a decimal age to be rejected. This was **1 failing test** in that initial run.

**Correction:** Updated `validate_age()` to accept only integer values or digit-only strings from 0 to 120. Values such as `2.5`, `20.0` as text, and `True` are rejected. The constructor and registration input now follow the same whole-number rule.

**Count:** 1 failed test in the initial run; corrected and retested.

## Current test result

Command:

```bash
python -m unittest -v test_project.py
```

Result after corrections: **16 tests passed, 0 failed**.

## Expected validation messages are not software errors

The program intentionally displays messages such as `Invalid ID`, `Invalid age`, `Patient not found`, and `Invalid symptom selection` when a user enters incorrect data or requests a patient that does not exist. These are expected validation responses, not programming errors.

## Note for the team

Run the test command on the team's own computer before submission and keep a screenshot of the actual output if the instructor requests evidence. Do not describe an error as having been reported by the instructor unless that feedback was actually given.
