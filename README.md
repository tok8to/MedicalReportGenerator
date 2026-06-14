# Medical Report Generator

## 📄 **Description**
The Medical Report Generator is a desktop application designed to create and manage medical reports. It allows you to:
- Insert patient data, assessments, diagnoses, and prescriptions.
- Generate AI-powered prescriptions based on assessment details.
- Store reports in a local database.
- Export reports as PDF files.
- View and manage stored reports.

## 🛠️ **Features**
- **AI Prescription Generator:** Automatically generates prescriptions based on patient assessment using an AI model.
- **PDF Report Generation:** Export medical reports as PDF files with formatted content.
- **Database Integration:** Save, retrieve, and display reports from a local database.
- **Scrollable UI:** Smooth scrolling functionality for better navigation.
- **Validation:** Automatic date formatting and input validation for accuracy.

---

## 💻 **Installation Guide**

### 1. **Prerequisites**
Ensure you have the following installed:
- Python (version 3.8 or later)
- Pip (Python package manager)
- Replace AI gemini API KEY

### 2. **Install Required Libraries**
Open the terminal or command prompt and run the following commands:
```
pip install tkinter sqlalchemy reportlab
pip install -q -U google-genai

```

### 3. **Database Setup**
No need for external configurations—the app uses SQLite, a local database that automatically initializes.

---

## 🚀 **Usage Instructions**

### **Step 1: Running the Application**
1. Open a terminal or command prompt.
2. Navigate to the project folder using:
```
cd path/to/your/project
```
3. Run the application with:
```
python ui.py
```

### **Step 2: Using the Application**
- **Insert Patient Data:** Fill in the fields with patient information.
- **Generate AI Prescription:** Click the "Generate AI Prescription" button after entering the assessment.
- **Save Report:** Click "Insert Medical Report" to save the data to the database.
- **Generate PDF:** Enter a medical number and click "Generate PDF" to export a report.
- **View Database:** Click "Show Database" to view saved reports.

### **Step 3: PDF Report Generation**
The PDF report will be saved in a `Generated_Reports` folder within the project directory. The file name will follow this format:
```
<PatientName>_Medical_Report_<VisitDate>.pdf
```

---

## 🛠️ **Troubleshooting**
- **Error:** `No module named 'tkinter'`
    - Solution: Install tkinter by running:
    ```
    pip install tk
    ```
- **Error:** `Database connection issues`
    - Solution: Ensure the `database.py` file is properly configured and accessible.

---

## 📚 **File Structure**
```
/medical_report_generator
 ├── ai_prescription.py        # AI prescription generation logic
 ├── database.py                # Database connection and ORM models
 ├── generate_pdf.py            # PDF report generation
 ├── ui.py                      # User interface
 ├── README.md                  # Documentation
 ├── Generated_Reports/         # Exported PDF reports
```
---

## 💡 Credits

This project was developed by Raine Sebastian Flores.  
Special thanks to GEMINI AI prescription generation assistance.
Aswell as ChatGPT's Debugging Assistance.  
Database management powered by SQLAlchemy.  
PDF generation with ReportLab.  

