import os
import tempfile
import unittest

from patient import (
    Patient, PatientRegistry, patients, registry, find_patient,
    validate_patient_id, validate_age, parse_symptom_choices, SYMPTOMS
)
from examination import suggest_tests


class SymptomCheckerTests(unittest.TestCase):
    def setUp(self):
        patients.clear()

    def tearDown(self):
        patients.clear()

    def test_patient_object_stores_details(self):
        patient = Patient("101", "Alex Example", 20)
        self.assertEqual(patient.patient_id, "101")
        self.assertEqual(patient.name, "Alex Example")
        self.assertEqual(patient.age, 20)
        self.assertEqual(patient.symptoms, [])

    def test_patient_id_accepts_letters_numbers_and_hyphen(self):
        self.assertTrue(validate_patient_id("PT-101"))

    def test_patient_id_rejects_empty_or_spaces(self):
        self.assertFalse(validate_patient_id(""))
        self.assertFalse(validate_patient_id("   "))
        self.assertFalse(validate_patient_id("ID 101"))

    def test_age_accepts_boundaries(self):
        self.assertTrue(validate_age(0))
        self.assertTrue(validate_age(120))

    def test_age_rejects_invalid_values(self):
        for age in (-1, 121, "abc", 2.5, "20.0", "", True):
            self.assertFalse(validate_age(age))

    def test_registry_adds_and_finds_patient(self):
        patient = Patient("101", "Alex Example", 20)
        registry.add_patient(patient)
        self.assertIs(find_patient("101"), patient)

    def test_find_patient_returns_none_for_unknown_id(self):
        self.assertIsNone(find_patient("999"))

    def test_duplicate_patient_id_is_rejected(self):
        registry.add_patient(Patient("101", "Alex", 20))
        with self.assertRaises(ValueError):
            registry.add_patient(Patient("101", "Sam", 21))

    def test_symptom_selection_accepts_valid_numbers(self):
        self.assertEqual(parse_symptom_choices("1, 2, 5"),
                         [SYMPTOMS[0], SYMPTOMS[1], SYMPTOMS[4]])

    def test_symptom_selection_removes_duplicates(self):
        self.assertEqual(parse_symptom_choices("1,1,2"),
                         [SYMPTOMS[0], SYMPTOMS[1]])

    def test_symptom_selection_rejects_out_of_range_and_text(self):
        for choices in ("0", "99", "abc", "1,x", ""):
            with self.subTest(choices=choices):
                with self.assertRaises(ValueError):
                    parse_symptom_choices(choices)

    def test_save_and_load_patient_records(self):
        registry.add_patient(Patient("102", "Sam Example", 22, ["Headache"]))
        with tempfile.TemporaryDirectory() as folder:
            filename = os.path.join(folder, "patients.json")
            registry.save(filename)
            patients.clear()
            registry.load(filename)
            loaded = find_patient("102")
            self.assertIsNotNone(loaded)
            self.assertEqual(loaded.name, "Sam Example")
            self.assertEqual(loaded.symptoms, ["Headache"])

    def test_load_rejects_duplicate_ids_in_file(self):
        with tempfile.TemporaryDirectory() as folder:
            filename = os.path.join(folder, "bad.json")
            with open(filename, "w", encoding="utf-8") as file:
                file.write('[{"patient_id":"1","name":"A","age":20},'
                           '{"patient_id":"1","name":"B","age":21}]')
            with self.assertRaises(ValueError):
                registry.load(filename)

    def test_respiratory_symptom_suggests_respiratory_test(self):
        result = suggest_tests(["Fever", "Cough"])
        self.assertTrue(any("respiratory virus test" in item for item in result))

    def test_urinary_symptom_suggests_urine_test(self):
        result = suggest_tests(["Pain when urinating"])
        self.assertTrue(any("urine test" in item for item in result))

    def test_no_matching_symptom_returns_general_message(self):
        result = suggest_tests(["Headache"])
        self.assertTrue(len(result) > 0)
        self.assertIn("healthcare professional", result[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
