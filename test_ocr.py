from ocr import extract_text
from document_classifier import classify_document
from extractor import extract_name, extract_aadhaar, extract_dob

text = extract_text("aadhaar.jpeg")

doc_type = classify_document(text)
name = extract_name(text)
aadhaar = extract_aadhaar(text)
dob = extract_dob(text)

print("Document Type:", doc_type)
print("Extracted Name:", name)
print("Aadhaar:", aadhaar)
print("DOB:", dob)
print("\nFull Text:\n", text)