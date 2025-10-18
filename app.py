from flask import Flask, render_template, request, send_file
from gtts import gTTS
import PyPDF2
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert_pdf_to_audio():
    if 'pdf' not in request.files:
        return "No file uploaded", 400

    pdf_file = request.files['pdf']

    # Save uploaded PDF temporarily
    pdf_path = os.path.join("static", pdf_file.filename)
    pdf_file.save(pdf_path)

    # Read PDF text
    reader = PyPDF2.PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content

    if not text.strip():
        return "No readable text found in PDF", 400

    # Convert to speech
    tts = gTTS(text)
    output_path = os.path.join("static", "output.mp3")
    tts.save(output_path)

    return send_file(output_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
