# Marwa (ID: 202600911): Patient registration and symptom selection
# Stores patient information, validates input, and supports saving/loading.

import json

SYMPTOMS = [
    "Fever", "Cough", "Sore throat", "Runny nose", "Headache",
    "Stomach pain", "Nausea", "Vomiting", "Diarrhea", "Dizziness",
    "Tiredness", "Skin rash", "Pain when urinating",
    "Frequent urination", "Shortness of breath", "Chest pain"
]


def validate_patient_id(patient_id):
    """Return True when an ID is non-empty and uses letters, digits, or hyphens."""
    patient_id = str(patient_id).strip()
    return bool(patient_id) and all(
        character.isalnum() or character == "-" for character in patient_id
    )


def validate_age(age):
    """Accept integer ages from 0 through 120 (or digit-only strings)."""
    if isinstance(age, bool):
        return False
    if isinstance(age, int):
        numeric_age = age
    elif isinstance(age, str) and age.strip().isdigit():
        numeric_age = int(age.strip())
    else:
        return False
    return 0 <= numeric_age <= 120


def parse_symptom_choices(choices):
    """Convert comma-separated menu numbers into symptom names.

    Raises ValueError if any selection is empty, non-numeric, or out of range.
    Duplicate selections are ignored.
    """
    selected = []
    parts = [part.strip() for part in str(choices).split(",")]
    if not parts or any(not part for part in parts):
        raise ValueError("Enter one or more symptom numbers separated by commas.")

    for part in parts:
        if not part.isdigit():
            raise ValueError("Symptom selections must be numbers.")
        number = int(part)
        if not 1 <= number <= len(SYMPTOMS):
            raise ValueError("Choose a number from 1 to " + str(len(SYMPTOMS)) + ".")
        symptom = SYMPTOMS[number - 1]
        if symptom not in selected:
            selected.append(symptom)
    return selected


class Patient:
    """Represents one patient and their selected symptoms."""

    def __init__(self, patient_id, name, age, symptoms=None):
        if not validate_patient_id(patient_id):
            raise ValueError("Patient ID must contain letters, numbers, or hyphens.")
        if not str(name).strip():
            raise ValueError("Patient name cannot be empty.")
        if not validate_age(age):
            raise ValueError("Age must be a whole number from 0 to 120.")

        self.patient_id = str(patient_id).strip()
        self.name = str(name).strip()
        self.age = int(age)
        self.symptoms = list(symptoms) if symptoms else []

    def to_dictionary(self):
        """Return patient details in a format that can be saved as JSON."""
        return {
            "patient_id": self.patient_id,
            "name": self.name,
            "age": self.age,
            "symptoms": self.symptoms
        }


class PatientRegistry:
    """Manages patients using a dictionary keyed by patient ID."""

    def __init__(self):
        self.records = {}

    def add_patient(self, patient):
        """Add a patient; reject an ID that is already registered."""
        if patient.patient_id in self.records:
            raise ValueError("A patient with this ID already exists.")
        self.records[patient.patient_id] = patient

    def find_patient(self, patient_id):
        """Find and return a patient, or None if the ID is not registered."""
        return self.records.get(str(patient_id).strip())

    def save(self, filename="patients.json"):
        """Save all patient records to a JSON file."""
        data = [patient.to_dictionary() for patient in self.records.values()]
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load(self, filename="patients.json"):
        """Load patient records from JSON, replacing the current records."""
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("The saved patient file has an invalid format.")

        loaded_records = {}
        for item in data:
            if not isinstance(item, dict):
                raise ValueError("A patient record in the file is invalid.")
            patient = Patient(
                item.get("patient_id"),
                item.get("name"),
                item.get("age"),
                item.get("symptoms", [])
            )
            # Check loaded symptom names instead of trusting file contents.
            if (not isinstance(patient.symptoms, list) or
                    any(symptom not in SYMPTOMS for symptom in patient.symptoms)):
                raise ValueError("A saved symptom selection is invalid.")
            if patient.patient_id in loaded_records:
                raise ValueError("The saved file contains duplicate patient IDs.")
            loaded_records[patient.patient_id] = patient

        self.records.clear()
        self.records.update(loaded_records)


registry = PatientRegistry()
# Dictionary of patients, retained as a simple name for tests and other modules.
patients = registry.records


def find_patient(patient_id):
    return registry.find_patient(patient_id)


def register_patient():
    print("\n--- Patient Registration ---")
    patient_id = input("Patient ID (letters, numbers, or hyphens): ").strip()
    if not validate_patient_id(patient_id):
        print("Invalid ID. Use letters, numbers, or hyphens only.")
        return
    if find_patient(patient_id) is not None:
        print("A patient with this ID already exists.")
        return

    name = input("Patient name: ").strip()
    if not name:
        print("Patient name cannot be empty.")
        return

    age_text = input("Age: ").strip()
    if not age_text.isdigit() or not validate_age(age_text):
        print("Invalid age. Enter a whole number from 0 to 120.")
        return

    try:
        registry.add_patient(Patient(patient_id, name, age_text))
        print("Patient registered successfully.")
    except ValueError as error:
        print(error)


def add_symptoms():
    print("\n--- Choose Patient Symptoms ---")
    patient_id = input("Enter patient ID: ").strip()
    patient = find_patient(patient_id)

    if patient is None:
        print("Patient not found.")
        return

    print("\nChoose the numbers of the symptoms. You can choose more than one.")
    for number, symptom in enumerate(SYMPTOMS, start=1):
        print(str(number) + ". " + symptom)

    choices = input("Enter numbers separated by commas (example: 1, 2, 5): ")
    try:
        patient.symptoms = parse_symptom_choices(choices)
        print("Symptoms saved:", ", ".join(patient.symptoms))
    except ValueError as error:
        print("Invalid symptom selection:", error)


def show_patient():
    print("\n--- Patient Information ---")
    patient_id = input("Enter patient ID: ").strip()
    patient = find_patient(patient_id)

    if patient is None:
        print("Patient not found.")
    else:
        print("Patient ID:", patient.patient_id)
        print("Name:", patient.name)
        print("Age:", patient.age)
        print("Symptoms:", ", ".join(patient.symptoms) if patient.symptoms else "None")


def save_patients():
    filename = input("Save filename (press Enter for patients.json): ").strip()
    if not filename:
        filename = "patients.json"
    try:
        registry.save(filename)
        print("Patient records saved to", filename)
    except OSError as error:
        print("Could not save the file:", error)


def load_patients():
    filename = input("Load filename (press Enter for patients.json): ").strip()
    if not filename:
        filename = "patients.json"
    try:
        registry.load(filename)
        print("Patient records loaded from", filename)
    except (OSError, ValueError, TypeError) as error:
        print("Could not load patient records:", error)
