Automated Quiz Generator - skeleton
-----------------------------------
How to run:
1. Create virtualenv, install requirements: pip install -r requirements.txt
2. Run: python app.py
3. POST a PDF to /upload (multipart/form-data) to receive generated question placeholders.

Notes:
- This scaffold uses PyPDF2 for extraction and a placeholder question generator.
- To generate high-quality MCQs and short-answer questions, integrate an AI API (OpenAI, local LLM, etc.) in generate_questions_from_text().
- Add MongoDB connection and storage logic as needed.
