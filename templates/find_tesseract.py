import os

def find_tesseract():
    possible_paths = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"
    ]
    for path in possible_paths:
        if os.path.exists(path):
            print("Tesseract found at:", path)
            return path
    print("Tesseract not found in default locations.")
    return None

find_tesseract()
