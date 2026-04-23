MEDICAL_KNOWLEDGE = {
    "common cold": {
        "symptoms": ["runny nose", "sore throat", "cough", "sneezing", "mild fever", "headache"],
        "severity": "Mild",
        "action": "Home care",
        "remedies": ["Rest", "Drink fluids", "Honey and lemon tea", "Steam inhalation"],
        "warning_signs": ["Fever above 39°C", "Difficulty breathing", "Symptoms lasting more than 10 days"]
    },
    "influenza": {
        "symptoms": ["high fever", "body aches", "fatigue", "headache", "chills", "sore throat"],
        "severity": "Moderate",
        "action": "See a doctor",
        "remedies": ["Rest", "Fluids", "Over-the-counter fever reducers"],
        "warning_signs": ["Difficulty breathing", "Chest pain", "Confusion", "Severe vomiting"]
    },
    "allergies": {
        "symptoms": ["sneezing", "itchy eyes", "runny nose", "rash", "watery eyes"],
        "severity": "Mild",
        "action": "Home care or antihistamines",
        "remedies": ["Avoid allergens", "Antihistamines", "Nasal rinse"],
        "warning_signs": ["Difficulty breathing", "Swelling of face or throat"]
    },
    "gastroenteritis": {
        "symptoms": ["nausea", "vomiting", "diarrhea", "stomach cramps", "fever"],
        "severity": "Mild to Moderate",
        "action": "Home care",
        "remedies": ["Stay hydrated", "BRAT diet", "Rest", "Electrolyte drinks"],
        "warning_signs": ["Blood in stool", "Severe dehydration", "High fever", "Symptoms over 3 days"]
    },
    "migraine": {
        "symptoms": ["severe headache", "nausea", "light sensitivity", "throbbing pain", "vision changes"],
        "severity": "Moderate",
        "action": "See a doctor",
        "remedies": ["Dark quiet room", "Cold compress", "Pain relievers", "Stay hydrated"],
        "warning_signs": ["Sudden worst headache", "Numbness", "Speech difficulty", "Vision loss"]
    },
    "hypertension": {
        "symptoms": ["headache", "dizziness", "blurred vision", "chest pain", "shortness of breath"],
        "severity": "Severe",
        "action": "See a doctor immediately",
        "remedies": ["Reduce salt", "Exercise", "Medication as prescribed"],
        "warning_signs": ["Chest pain", "Stroke symptoms", "Severe headache", "Vision problems"]
    }
}

def search_knowledge_base(symptoms_text):
    symptoms_text = symptoms_text.lower()
    matches = []
    
    for condition, data in MEDICAL_KNOWLEDGE.items():
        score = 0
        for symptom in data["symptoms"]:
            if symptom in symptoms_text:
                score += 1
        if score > 0:
            matches.append((condition, score, data))
    
    matches.sort(key=lambda x: x[1], reverse=True)
    return matches[:3]