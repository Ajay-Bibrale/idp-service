# from flask import Flask, jsonify

# app = Flask(__name__)

# @app.route('/')
# def home():
#     return jsonify({
#         "message": "IDP Service Running"
#     })

# if __name__ == '__main__':
#     app.run(debug=True)


from flask import Flask, request, jsonify
from ocr import extract_text
from document_classifier import classify_document
from extractor import extract_name, extract_aadhaar, extract_dob
from validator import validate_aadhaar, validate_name, calculate_confidence

app = Flask(__name__)

@app.route('/process', methods=['POST'])
#new added
@app.route('/')
def home():
    return "IDP API is running 🚀"
#new above
def process_document():
    file = request.files.get('document')

    file_path = file.filename
    file.save(file_path)

    # OCR
    text = extract_text(file_path)

    # Classification
    doc_type = classify_document(text)

    # Extraction
    name = extract_name(text)
    aadhaar = extract_aadhaar(text)
    dob = extract_dob(text)

    aadhaar_valid = validate_aadhaar(aadhaar)
    name_valid = validate_name(name)

    status = "Verified" if aadhaar_valid and name_valid else "Review Needed"
    confidence = calculate_confidence(aadhaar_valid, name_valid, dob)

    return jsonify({
    "document_type": doc_type,
    "name": name,
    "aadhaar": aadhaar,
    "dob": dob,
    "aadhaar_valid": aadhaar_valid,
    "name_valid": name_valid,
    "status": status,
    "confidence": confidence
})
    
if __name__ == '__main__':
    app.run(debug=True)