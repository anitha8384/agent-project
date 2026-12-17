
from flask import Flask, render_template, request, send_file
from werkzeug.utils import secure_filename
from modules.document_reader import extract_text_from_pdf
from modules.compliance_checker import check_compliance
from modules.risk_analyzer import analyze_risks
from modules.audit_report import generate_audit_report
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
REPORT_FOLDER = "reports"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    if "file" not in request.files:
        return "No file selected", 400

    file = request.files["file"]

    if file.filename == "":
        return "Please select a PDF", 400

    if not file.filename.lower().endswith(".pdf"):
        return "Only PDF files are allowed", 400

    filename = secure_filename(file.filename)
    filepath = os.path.join(UPLOAD_FOLDER, filename)

    file.save(filepath)

    try:
        extracted_text = extract_text_from_pdf(filepath)

        if not extracted_text.strip():
            return "No readable text found in PDF", 400

        compliance_results = check_compliance(extracted_text)

        risks = analyze_risks(compliance_results)

        report_name = "audit_report.pdf"

        report_path = generate_audit_report(
            compliance_results,
            risks,
            report_name
        )

        return render_template(
            "result.html",
            filename=filename,
            compliance_results=compliance_results,
            risks=risks,
            report_name=report_name
        )

    except Exception as error:
        return f"Analysis failed: {error}", 500


@app.route("/download/<filename>")
def download_report(filename):

    if filename != "audit_report.pdf":
        return "Invalid report", 404

    return send_file(
        os.path.join(REPORT_FOLDER, filename),
        as_attachment=True
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)