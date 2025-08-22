from flask import Flask, render_template, request
from PIL import Image
import pytesseract
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Set the path to local tesseract.exe (update if needed)
pytesseract.pytesseract.tesseract_cmd = os.path.join(os.getcwd(), 'tesseract.exe')

@app.route('/', methods=['GET', 'POST'])
def home():
    extracted_text = ""
    image_path = None
    if request.method == 'POST':
        if 'image' in request.files:
            image_file = request.files['image']
            if image_file.filename != "":
                image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_file.filename)
                image_file.save(image_path)
                text = pytesseract.image_to_string(Image.open(image_path))
                extracted_text = text
    return render_template('index.html', text=extracted_text, image_path=image_path)

if __name__ == '__main__':
    app.run(debug=True)
