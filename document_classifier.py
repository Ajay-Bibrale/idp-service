# def classify_document(text):
#     text = text.lower()

#     if "government of india" in text or "aadhaar" in text:
#         return "Aadhaar"
    
#     elif "income tax" in text or "permanent account number" in text:
#         return "PAN"
    
#     else:
#         return "Unknown"



def classify_document(text):
    text = text.lower()

    # Aadhaar detection (flexible)
    if "india" in text or "aadhaar" in text or "uidai" in text:
        return "Aadhaar"
    
    # PAN detection
    elif "income tax" in text or "permanent account number" in text:
        return "PAN"
    
    else:
        return "Unknown"