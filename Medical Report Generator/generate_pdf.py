# Define all required libraries
import os
from datetime import datetime
from database import SessionLocal, MedicalReport
import reportlab.lib.colors as rl_colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle


def sanitize_filename(name):
    """Removes invalid characters from the filename."""
    return "".join(c for c in name if c.isalnum() or c in (" ", "_", "-")).rstrip()


def format_date(date_str):
    """Converts 'MM.DD.YYYY' to 'YYYY-MM-DD' (ISO format)."""
    try:
        return datetime.strptime(date_str, "%m.%d.%Y").strftime("%Y-%m-%d")
    except ValueError:
        print(f"❌ Invalid date format in database: {date_str}")
        return "Invalid Date"


def generate_medical_report(med_number):
    session = SessionLocal()
    report = session.query(MedicalReport).filter_by(med_number=med_number).first()
    session.close()

    if not report:
        print(f"❌ No report found for the given medical number: {med_number}")
        return

    # Generate folder for reports
    folder_name = "Generated_Reports"
    os.makedirs(folder_name, exist_ok=True)

    # Fix visit date formatting issue
    formatted_date = format_date(report.visit_date)
    if formatted_date == "Invalid Date":
        return

    # Generate safe file name
    safe_patient_name = sanitize_filename(report.patient_name)
    filename = f"{safe_patient_name}_Medical_Report_{formatted_date}.pdf"
    file_path = os.path.join(folder_name, filename)

    # Define document
    doc = SimpleDocTemplate(file_path, pagesize=A4)
    styles = getSampleStyleSheet()

    # --- Styles ---
    hospital_address_style = ParagraphStyle(
        'HospitalAddress',
        fontName='Helvetica',
        fontSize=10,
        textColor=rl_colors.black,
        spaceAfter=12,
        alignment=1,  # Center alignment
    )

    title_style = ParagraphStyle(
        'Title',
        fontName='Helvetica-Bold',
        fontSize=16,
        textColor=rl_colors.black,
        spaceAfter=14,
        alignment=1,  # Center alignment
    )

    section_header_style = ParagraphStyle(
        'SectionHeader',
        fontName='Helvetica-Bold',
        fontSize=12,
        textColor=rl_colors.green,
        spaceAfter=8,
    )

    label_style = ParagraphStyle(
        'Label',
        fontName='Helvetica-Bold',
        fontSize=10,
        textColor=rl_colors.green,
        spaceAfter=2,
    )

    normal_style = ParagraphStyle(
        'Normal',
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=rl_colors.black,
        spaceAfter=6
    )

    subsection_header_style = ParagraphStyle(
        'SubsectionHeader',
        fontName='Helvetica-Bold',
        fontSize=11,
        textColor=rl_colors.HexColor("#3A9D8F"),
        spaceAfter=6,
    )

    content_style = ParagraphStyle(
        'Content',
        fontName='Times-Roman',
        fontSize=10,
        leading=14,
        textColor=rl_colors.black,
        spaceAfter=10,
    )

    # --- PDF Content ---
    elements = []
    elements.append(Paragraph("MEDICAL REPORT", title_style))
    elements.append(Spacer(1, 12))

    # --- Visit Info ---
    elements.append(Paragraph("Visit Info", section_header_style))

    visit_table = Table([
        ["Visit Date:", formatted_date],
        ["Doctor's Name:", report.doctor_name],
        ["Specialization:", report.specialization, "", ""]
    ])

    visit_table.setStyle(TableStyle([

        # Text Style (Black and Normal)
        ('TEXTCOLOR', (1, 0), (-1, -1), rl_colors.black),
        ('FONTNAME', (1, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (1, 0), (-1, -1), 10),

        # Cell Padding
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    elements.append(visit_table)
    elements.append(Spacer(1, 12))
    visit_table.hAlign = 'LEFT'

    # --- Patient Info ---
    elements.append(Paragraph("Patient Info", section_header_style))

    patient_table = Table([
        ["Full Name:", report.patient_name],
        ["Birth Date:", format_date(report.birth_date)],
        ["Med. Number:", report.med_number],
        ["Phone:", report.phone],
        ["Email:", report.email, "", ""]
    ])

    patient_table.setStyle(TableStyle([

        # Text Style (Black and Normal)
        ('TEXTCOLOR', (1, 0), (-1, -1), rl_colors.black),
        ('FONTNAME', (1, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (1, 0), (-1, -1), 10),

        # Cell Padding
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))

    elements.append(patient_table)
    elements.append(Spacer(1, 12))
    patient_table.hAlign = 'LEFT'

    # --- Medical Details with Top and Bottom Padding ---
    for title, content in [("Assessment", report.assessment),
                           ("Diagnosis", report.diagnosis)]:

        # Add padding above the section header
        elements.append(Spacer(1, 6))  # Top padding for separation

        # Section header with consistent space
        elements.append(Paragraph(title, ParagraphStyle(
            'SectionHeaderStyle',
            fontName='Helvetica-Bold',
            fontSize=12,
            textColor=rl_colors.green,
            spaceBefore=6,  # Space above the title
            spaceAfter=8  # Space below the title
        )))

        # Split content into lines
        content_lines = content.strip().split('\n') if content else ["N/A"]

        for line in content_lines:
            elements.append(Paragraph(line, ParagraphStyle(
                'ContentStyle',
                fontName='Helvetica',
                fontSize=10,
                leading=18,  # Increased line spacing
                textColor=rl_colors.black,
                leftIndent=5,
                spaceBefore=1,  # Space above each line
                spaceAfter=1  # Space below each line
            )))

        # Add bottom padding between sections
        elements.append(Spacer(1, 1))  # Bottom padding

    # --- Prescription Section ---
    elements.append(Spacer(1, 1))  # Add extra padding above Prescription

    # Prescription Header with consistent style
    elements.append(Paragraph("Prescription", ParagraphStyle(
        'PrescriptionHeader',
        fontName='Helvetica-Bold',
        fontSize=12,
        textColor=rl_colors.green,
        spaceBefore=6,  # Space above the header
        spaceAfter=8  # Space below the header
    )))

    # Prescription Content Styling
    prescription_style = ParagraphStyle(
        'PrescriptionStyle',
        fontName='Helvetica',
        fontSize=10,
        leading=18,  # Increased line spacing
        textColor=rl_colors.black,
        leftIndent=5,
        spaceBefore=1,  # Space above each line
        spaceAfter=1  # Space below each line
    )

    # Split prescription into lines and render each line separately
    prescription_lines = report.prescription.strip().split('\n') if report.prescription else ["N/A"]

    for line in prescription_lines:
        elements.append(Paragraph(line, prescription_style))

    # Add bottom padding after Prescription section
    elements.append(Spacer(1, 6))  # Bottom padding

    doc.build(elements)
    print(f"✅ PDF report saved as {file_path}")


# Example Execution
if __name__ == "__main__":
    med_number = input("Enter medical number to generate report: ")
    generate_medical_report(med_number)
