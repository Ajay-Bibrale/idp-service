# import pytesseract
# import cv2

# def extract_text(image_path):
#     image = cv2.imread(image_path)

#     # convert to grayscale
#     gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#     # apply threshold
#     _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

#     text = pytesseract.image_to_string(thresh)

#     return text


import pytesseract
import cv2
import numpy as np
from pdf2image import convert_from_path

def extract_text(image_path):
    
    # If PDF → convert to image
    if image_path.endswith(".pdf"):
        pages = convert_from_path(image_path, first_page=1, last_page=1)
        image = pages[0]
        image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
    else:
        image = cv2.imread(image_path)

    # preprocessing
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

    text = pytesseract.image_to_string(thresh)

    return text