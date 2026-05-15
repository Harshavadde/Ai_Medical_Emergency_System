EMERGENCY_KEYWORDS = [
    "chest pain",
    "difficulty breathing",
    "shortness of breath",
    "stroke",
    "heart attack",
    "seizure",
    "unconscious",
    "heavy bleeding",
    "blood vomiting",
    "severe burn",
    "poison",
    "cannot breathe",
    "loss of consciousness",
    "suicide",
    "emergency"
]


def detect_emergency(question):

    question = question.lower()

    for keyword in EMERGENCY_KEYWORDS:

        if keyword in question:
            return True

    return False