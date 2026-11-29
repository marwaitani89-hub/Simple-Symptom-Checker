# Nour (ID: 202606666): General test suggestions
# Gives simple examples of tests or next steps a healthcare professional may consider.
# This is educational information, not a diagnosis.

def suggest_tests(symptoms):
    tests = []

    if any(symptom in symptoms for symptom in
           ["Fever", "Cough", "Sore throat", "Runny nose"]):
        tests.append("A healthcare professional may consider a respiratory virus test.")

    if "Pain when urinating" in symptoms or "Frequent urination" in symptoms:
        tests.append("A healthcare professional may consider a urine test.")

    if "Stomach pain" in symptoms or "Vomiting" in symptoms or "Diarrhea" in symptoms:
        tests.append("A healthcare professional may decide whether any tests are needed after an examination.")

    if "Skin rash" in symptoms:
        tests.append("A healthcare professional should examine the rash before deciding on tests.")

    if not tests:
        tests.append("The appropriate tests depend on a healthcare professional's examination.")

    return tests
