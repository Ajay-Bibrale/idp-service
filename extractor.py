import re
import re

def extract_name(text):
    lines = text.split('\n')

    for i, line in enumerate(lines):
        line = line.strip()

        # Look for DOB line
        if "date" in line.lower() or re.search(r"\d{2}[/-]\d{2}[/-]\d{4}", line):
            
            # Try previous lines (name is usually above DOB)
            for j in range(i-1, max(i-4, -1), -1):
                candidate = lines[j].strip()

                if len(candidate) < 5:
                    continue

                if any(char.isdigit() for char in candidate):
                    continue

                # Check if it looks like a name (2–4 words, alphabets only)
                words = candidate.split()
                if 2 <= len(words) <= 4 and all(word.isalpha() for word in words):
                    return candidate

    return "Not Found"

def extract_aadhaar(text):
    pattern = r"\b\d{4}\s?\d{4}\s?\d{4}\b"
    match = re.search(pattern, text)

    if match:
        return match.group()
    
    return "Not Found"


import re

def extract_dob(text):
    # pattern for date formats: DD/MM/YYYY or DD-MM-YYYY
    pattern = r"\b\d{2}[/-]\d{2}[/-]\d{4}\b"
    
    match = re.search(pattern, text)

    if match:
        return match.group()
    
    return "Not Found"