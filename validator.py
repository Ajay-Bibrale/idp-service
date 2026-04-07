# def validate_aadhaar(aadhaar):
#     return len(aadhaar.replace(" ", "")) == 12

def validate_aadhaar(aadhaar):
    if aadhaar == "Not Found":
        return False

    # remove spaces
    aadhaar = aadhaar.replace(" ", "")

    # check length
    if len(aadhaar) == 12 and aadhaar.isdigit():
        return True

    return False


def validate_name(name):
    if name == "Not Found":
        return False

    words = name.split()

    # name should have 2–4 words
    if 2 <= len(words) <= 4:
        return True

    return False


def calculate_confidence(aadhaar_valid, name_valid, dob):
    score = 0

    if aadhaar_valid:
        score += 0.5   # Aadhaar is most important

    if name_valid:
        score += 0.3

    if dob != "Not Found":
        score += 0.2

    return round(score, 2)