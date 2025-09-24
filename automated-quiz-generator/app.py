from flask import Flask, request, jsonify
from PyPDF2 import PdfReader
import os

app = Flask(__name__)

def extract_text_from_pdf(path):
    reader = PdfReader(path)
    text = []
    for page in reader.pages:
        text.append(page.extract_text() or "")
    return "\n".join(text)

# Placeholder: integrate with an AI API to generate questions
def generate_questions_from_text(text):
    # Example naive split into sentences — replace with AI integration
    sentences = [s.strip() for s in text.split('.') if s.strip()]
    # create simple MCQ placeholders
    questions = []
    for i, s in enumerate(sentences[:10], start=1):
        questions.append({
            "id": i,
            "question": s[:120] + '...',
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Option A"
        })
    return questions

@app.route('/upload', methods=['POST'])
def upload_pdf():
    if 'file' not in request.files:
        return jsonify({"error":"no file"}), 400
    f = request.files['file']
    path = os.path.join('/tmp', f.filename)
    f.save(path)
    text = extract_text_from_pdf(path)
    questions = generate_questions_from_text(text)
    return jsonify({"questions": questions})

if __name__ == '__main__':
    app.run(debug=True)
