from flask import Flask, request, jsonify
from parsing import ParsedDocument
from errors import (
    PasswordProtectedError, CorruptedFileError,
    OversizedFileError, UnsupportedFormatError,
    TextExtractionFailure, AppError
)
from checks import text_extraction, tables, images, multi_column
from scoring import compute_score, band_from_score, CLEAN_PASS_DISCLAIMER

app = Flask(__name__, static_folder='../frontend', static_url_path='')
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5 MB

DATA_DISCLAIMER = "Your resume is deleted after analysis and never stored."

@app.errorhandler(AppError)
def handle_app_error(error):
    return jsonify({"error": error.error_code, "message": error.message}), error.status_code

@app.route('/api/analyze', methods=['POST'])
def analyze():
    if 'resume' not in request.files:
        return jsonify({"error": "unsupported_format", "message": "No file uploaded."}), 400
    file = request.files['resume']
    if file.filename == '':
        return jsonify({"error": "unsupported_format", "message": "No file selected."}), 400
    if not file.filename.lower().endswith('.pdf'):
        raise UnsupportedFormatError()

    try:
        doc = ParsedDocument(file.stream)
    except PasswordProtectedError as e:
        raise
    except CorruptedFileError as e:
        raise

    issues = []
    try:
        text_extraction.check(doc)
    except TextExtractionFailure:
        issues.append({
            "type": "text_extraction_failure",
            "severity": "high",
            "found": "No readable text could be extracted. The file appears to be a scanned image or contains only pictures.",
            "why": "Most applicant tracking systems cannot read text from scanned images. Your resume will likely be unreadable.",
            "fix": "Create a text‑based PDF from your original document (e.g., save as PDF directly from Word or Google Docs, not scanned)."
        })

    issues.extend(tables.check(doc))
    issues.extend(images.check(doc))
    issues.extend(multi_column.check(doc))
    doc.close()

    score = compute_score(issues)
    band = band_from_score(score)

    return jsonify({
        "score": score,
        "band": band,
        "disclaimer": f"{CLEAN_PASS_DISCLAIMER} {DATA_DISCLAIMER}",
        "issues": issues
    })

@app.route('/')
def index():
    return app.send_static_file('index.html')

if __name__ == '__main__':
    app.run(debug=True)