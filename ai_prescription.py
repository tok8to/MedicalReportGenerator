# Define all required libraries
import re
from google import genai

# Checks if the Assessment Contains any Medical Terminologies
def validate_medical_content(text):
    """Validates if the text contains medical terms or seems assessment-related."""

    # List of common medical terms
    medical_keywords = [
        # Symptoms & Conditions
        "fever", "fatigue", "chills", "weakness", "weight loss", "malaise",
        "pain", "headache", "chest pain", "back pain", "joint pain",
        "nausea", "vomiting", "diarrhea", "constipation",
        "cough", "shortness of breath", "wheezing", "congestion",
        "dizziness", "lightheadedness", "fainting",
        "tremor", "seizures", "numbness", "tingling", "confusion",
        "memory loss", "disorientation", "slurred speech",
        "blurred vision", "double vision",
        "palpitations", "arrhythmia", "hypertension", "hypotension",
        "syncope", "edema",
        "swelling", "stiffness", "cramping", "tenderness",
        "muscle atrophy", "deformity", "reduced range of motion",
        "rash", "itching", "redness", "dryness", "flaking",
        "lesions", "blisters", "hives",

        # Diagnoses & Medical Conditions
        "pneumonia", "influenza", "tuberculosis", "covid-19",
        "strep throat", "gastroenteritis", "hepatitis",
        "urinary tract infection", "sepsis",
        "hypertension", "diabetes", "hyperlipidemia",
        "arthritis", "osteoporosis", "copd",
        "asthma", "chronic bronchitis",
        "stroke", "epilepsy", "multiple sclerosis", "migraine",
        "parkinson’s disease", "alzheimer’s disease", "neuropathy",
        "depression", "anxiety", "bipolar disorder",
        "schizophrenia", "ptsd", "ocd",

        # Medications & Drug Types
        "acetaminophen", "ibuprofen", "aspirin",
        "naproxen", "tramadol", "oxycodone",
        "amoxicillin", "azithromycin", "ciprofloxacin",
        "doxycycline", "cephalexin", "metronidazole",
        "lisinopril", "amlodipine", "metoprolol",
        "simvastatin", "atorvastatin", "rosuvastatin",
        "insulin", "metformin", "glipizide",
        "prednisone", "hydrocortisone", "dexamethasone",
        "omeprazole", "ranitidine", "pantoprazole",

        # Procedures & Tests
        "x-ray", "mri", "ct scan", "ultrasound",
        "biopsy", "endoscopy", "colonoscopy",
        "blood test", "urinalysis", "ecg", "ekg",
        "surgery", "chemotherapy", "radiation therapy",

        # Body Parts & Organs
        "heart", "lungs", "brain", "liver", "kidneys",
        "stomach", "intestines", "skin", "eyes", "ears",
        "muscles", "joints", "bones", "nerves",

        # Specialties
        "cardiology", "neurology", "orthopedics", "gastroenterology",
        "dermatology", "psychiatry", "oncology", "pediatrics",
        "endocrinology", "rheumatology", "urology", "gynecology"
    ]

    # Minimum length check (at least 5 words)
    if len(text.split()) < 5:
        return False

    # Keyword matching for medical relevance
    for keyword in medical_keywords:
        if re.search(rf'\b{keyword}\b', text, re.IGNORECASE):
            return True

    return False

# Generates Prescription
def generate_prescription(assessment):
    """Generates an AI-powered prescription based on patient assessment with validation."""

    # Validate input content
    if not validate_medical_content(assessment):
        return "⚠️ Input does not seem medically relevant. Please provide a detailed medical assessment."

    try:
        client = genai.Client(api_key="INPUT API KEY HERE")  # Replace with your actual API key

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=(
                f"Patient Assessment: {assessment}\n"
                "\nGenerate a prescription including:\n"
                "- Medication name(s) with dosage\n"
                "- Instructions for use in plain, patient-friendly language\n"
                "- Duration of treatment\n"
                "- Optional lifestyle or dietary recommendations\n"
                "\nFormat the output as:\n"
                "\nMedication:\n"
                "- [Medication Name] [Dosage] – [Instructions in plain language]\n"
                "\nDuration:\n"
                "- [Duration of treatment]\n"
                "\nAdvice:\n"
                "- [Lifestyle or dietary recommendations, clear and concise]\n"
                "\n:*AI-Generated Prescription. Please review with your doctor.*\n"
                "\nUse clear, concise, and patient-friendly language. Limit the output to 500 characters."
            )
        )
        return response.text.strip()

    except Exception as e:
        return f"Error: {str(e)}"
