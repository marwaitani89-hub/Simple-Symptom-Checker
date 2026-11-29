# Simple Symptom Checker

## Team members and contributions
- **Marwa** - ID `202600911` - patient registration and symptom selection (`patient.py`).
- **Nour** - ID `202606666` - general test suggestions (`examination.py`).
- **Perla** - ID `202606113` - main menu and possible-explanation section (`hospital.py`).

These responsibilities are based on the comments and team information in the original submitted files. See `AI_USE.md` for the AI-use disclosure and the independent-work clarification.

## Project overview
This beginner-level Python project allows a user to register a patient, choose symptoms, view general possible explanations, and see examples of tests a healthcare professional may consider. It demonstrates classes, dictionaries, validation, JSON file handling, modular functions, and automated tests.

**Educational-use notice:** The program does not diagnose medical conditions and must not be used to make healthcare decisions. A qualified healthcare professional should assess symptoms. For severe or urgent symptoms, seek help from a trusted adult and local emergency services. Use fictional data only; the project is not designed to store real patient records securely.

## Project files
- `patient.py` - Patient and PatientRegistry classes, dictionary storage, validation, symptom selection, and JSON save/load.
- `examination.py` - general test suggestions based on selected symptoms.
- `hospital.py` - interactive menu and possible-explanation section.
- `test_project.py` - 16 automated unit tests.
- `TEST_RECORDS.md` - descriptions of all 16 automated tests and manual checks.
- `AI_USE.md` - project-related AI-use disclosure and representative prompts for each student.
- `ERROR_LOG.md` - issues found during code review, their locations, corrections, and the test count.
- `PROJECT_REPORT.pdf` - final report describing the project, team contributions, three pseudocode assignments, and the flowchart requirement for each student.
- `PROJECT_REPORT.docx` - editable copy of the report.
- `sample_data.csv` - fictional example records for reference only; not automatically imported.

## Requirements
Python 3. No additional packages are needed to run the program or automated tests. Spyder or another Python environment may be used.

## Run in Spyder
1. Extract the ZIP file into a folder.
2. Open Spyder and set its working directory to the extracted folder.
3. Open `hospital.py` and press **F5**.
4. Use the menu in the IPython Console.

## Run from a terminal
From the extracted project folder, run:

```bash
python hospital.py
```

## Menu options
1. Register patient.
2. Choose patient symptoms.
3. Show possible explanations and test suggestions.
4. View patient information.
5. Save patient records.
6. Load patient records.
7. Exit.

For symptom selection, enter numbers separated by commas, for example `1, 2, 5`. Patient IDs must use letters, numbers, or hyphens and must be unique. Names cannot be blank. Ages must be whole numbers from 0 to 120.

## Save and load
Choose menu option **5** to save records. Press Enter to use `patients.json`, or enter another filename. Choose option **6** to load records from a JSON file. Loading replaces the records currently in memory.

## Run the tests
From the project folder, run:

```bash
python -m unittest -v test_project.py
```

The test suite contains 16 documented tests covering patient objects, ID and age validation, dictionary registry behavior, duplicate IDs, symptom validation, JSON save/load, and general test suggestions. The most recent run after the listed corrections passed all 16 tests. The team should run the command locally before submission. See `TEST_RECORDS.md` for the full list and `ERROR_LOG.md` for the issues found and corrected.
