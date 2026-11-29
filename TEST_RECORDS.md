# Test Records

## How to run
From the extracted project folder, run:

```bash
python -m unittest -v test_project.py
```

## Automated test cases
The `test_project.py` file contains 16 automated test methods:

1. `test_patient_object_stores_details` - a Patient object stores the supplied ID, name, age, and symptom list.
2. `test_patient_id_accepts_letters_numbers_and_hyphen` - a correctly formatted ID is accepted.
3. `test_patient_id_rejects_empty_or_spaces` - blank IDs and IDs containing spaces are rejected.
4. `test_age_accepts_boundaries` - ages 0 and 120 are accepted.
5. `test_age_rejects_invalid_values` - negative, over-limit, non-numeric, decimal, decimal-formatted text, boolean, and empty ages are rejected.
6. `test_registry_adds_and_finds_patient` - the registry stores and finds a patient.
7. `test_find_patient_returns_none_for_unknown_id` - an unknown ID returns `None`.
8. `test_duplicate_patient_id_is_rejected` - a second patient cannot be added with an existing ID.
9. `test_symptom_selection_accepts_valid_numbers` - valid menu numbers become symptom names.
10. `test_symptom_selection_removes_duplicates` - repeated choices are stored once.
11. `test_symptom_selection_rejects_out_of_range_and_text` - invalid, out-of-range, mixed, and empty choices are rejected.
12. `test_save_and_load_patient_records` - patient details are saved to and restored from JSON.
13. `test_load_rejects_duplicate_ids_in_file` - a saved file with repeated patient IDs is rejected.
14. `test_respiratory_symptom_suggests_respiratory_test` - respiratory symptoms return a general respiratory test suggestion.
15. `test_urinary_symptom_suggests_urine_test` - a urinary symptom returns a general urine test suggestion.
16. `test_no_matching_symptom_returns_general_message` - a symptom without a specific test rule returns the general professional-assessment message.

## Results
The project was run with Python's `unittest` framework while preparing this package. **16 tests passed and 0 failed.** The team should run the command above on its own computer before submitting and keep a screenshot of the actual local result if requested by the instructor.

## Manual checks for the team
Also run `hospital.py` and verify that the menu appears, a patient can be registered, duplicate IDs and invalid ages are rejected, symptoms can be selected, patient details and general suggestions are displayed, and records can be saved and loaded. Test an invalid menu choice. Add only genuine screenshots from the team's own run.
