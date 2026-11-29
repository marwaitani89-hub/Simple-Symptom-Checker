# Perla (ID: 202606113): Main menu and possible-explanation section
# Runs the program and gives general information, not a medical diagnosis.

from patient import (
    register_patient, add_symptoms, show_patient, find_patient,
    save_patients, load_patients
)
from examination import suggest_tests


def suggest_possible_causes():
    print("\n--- Symptom Information ---")
    patient_id = input("Enter patient ID: ").strip()
    patient = find_patient(patient_id)

    if patient is None:
        print("Patient not found.")
        return

    symptoms = patient.symptoms
    if not symptoms:
        print("Please add symptoms first.")
        return

    print("\nSelected symptoms:", ", ".join(symptoms))
    print("\nPossible explanations:")

    if "Fever" in symptoms and ("Cough" in symptoms or "Sore throat" in symptoms):
        print("- A respiratory infection, such as a cold, flu, or another virus, is one possibility.")
    elif "Runny nose" in symptoms and "Sore throat" in symptoms:
        print("- A common cold or another respiratory infection is one possibility.")
    elif "Stomach pain" in symptoms and ("Vomiting" in symptoms or "Diarrhea" in symptoms):
        print("- A stomach or intestinal infection is one possibility.")
    elif "Pain when urinating" in symptoms or "Frequent urination" in symptoms:
        print("- A urinary tract problem, including a possible infection, is one possibility.")
    elif "Headache" in symptoms and "Fever" in symptoms:
        print("- Several infections can cause headache with fever.")
    elif "Skin rash" in symptoms:
        print("- A rash can have many causes, including irritation, allergy, or infection.")
    elif "Dizziness" in symptoms:
        print("- Dizziness can have several causes. It needs more information and assessment.")
    else:
        print("- These symptoms can have several different causes. More assessment is needed.")

    print("\nPossible tests or next steps:")
    for test in suggest_tests(symptoms):
        print("-", test)

    print("\nIMPORTANT:")
    print("This program cannot diagnose a sickness.")
    print("Only a qualified healthcare professional can assess the patient.")
    print("For severe or urgent symptoms, get help from a trusted adult and local emergency services.")


def main():
    while True:
        print("\n========== HOSPITAL SYSTEM ==========")
        print("1. Register patient")
        print("2. Choose patient symptoms")
        print("3. Show possible explanations and test suggestions")
        print("4. View patient information")
        print("5. Save patient records")
        print("6. Load patient records")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register_patient()
        elif choice == "2":
            add_symptoms()
        elif choice == "3":
            suggest_possible_causes()
        elif choice == "4":
            show_patient()
        elif choice == "5":
            save_patients()
        elif choice == "6":
            load_patients()
        elif choice == "7":
            print("Thank you for using the hospital system.")
            break
        else:
            print("Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
