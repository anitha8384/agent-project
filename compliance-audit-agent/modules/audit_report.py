
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os


def generate_audit_report(compliance_results, risks, filename):

    os.makedirs("reports", exist_ok=True)

    report_path = os.path.join("reports", filename)

    pdf = canvas.Canvas(report_path, pagesize=A4)

    width, height = A4
    y = height - 50

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, y, "COMPLIANCE AUDIT REPORT")

    y -= 45

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Compliance Results")

    y -= 25

    pdf.setFont("Helvetica", 10)

    for item in compliance_results:
        pdf.drawString(
            50, y,
            f"{item['requirement']}: {item['status']}"
        )
        y -= 20

    y -= 20

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y, "Risk Analysis")

    y -= 25

    pdf.setFont("Helvetica", 10)

    for risk in risks:
        if y < 60:
            pdf.showPage()
            y = height - 50
            pdf.setFont("Helvetica", 10)

        pdf.drawString(
            50, y,
            f"{risk['area']} - {risk['risk_level']}"
        )

        y -= 20

    pdf.save()

    return report_path
