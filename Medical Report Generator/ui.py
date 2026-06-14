import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
from database import SessionLocal, MedicalReport
from generate_pdf import generate_medical_report
from ai_prescription import generate_prescription  # Import AI prescription function

def generate_ai_prescription():
    assessment_text = assessment_entry.get("1.0", tk.END).strip()

    if not assessment_text:
        messagebox.showerror("Error", "Assessment field is empty. Please enter the patient's assessment first.")
        return

    try:
        ai_prescription = generate_prescription(assessment_text)
        prescription_entry.delete("1.0", tk.END)
        prescription_entry.insert(tk.END, ai_prescription)
        messagebox.showinfo("Success", "AI Prescription Generated Successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate AI prescription: {str(e)}")


def generate_med_number(session):
    """Generates a new medical number by incrementing the latest one in the database."""
    last_report = session.query(MedicalReport).order_by(MedicalReport.id.desc()).first()

    if last_report and last_report.med_number.startswith("MC1"):
        last_number = int(last_report.med_number[3:])  # Extracts the numeric part
        new_number = last_number + 1
    else:
        new_number = 100000  # Start from MC100000 if no previous record exists

    return f"MC1{new_number}"
def format_date(date_str):
    """Formats the date to MM.DD.YYYY regardless of user input format."""
    try:
        # Replace spaces or slashes with dots
        date_str = date_str.replace(" ", ".").replace("/", ".")

        # Convert to datetime object (MM.DD.YYYY format)
        date_obj = datetime.strptime(date_str, "%m.%d.%Y")
        return date_obj.strftime("%m.%d.%Y")  # Return formatted date
    except ValueError:
        messagebox.showerror("Error", "Invalid date format. Please enter the date as MM DD YYYY.")
        return None

    # Function to Show Database Window
    # Function to Show Database Window with a Modernized Table
def show_database():
    db_window = tk.Toplevel(root)
    db_window.title("Medical Reports Database")
    db_window.geometry("800x400")
    db_window.configure(bg="#f4f4f4")  # Light gray background

    # Modern Style for Treeview
    style = ttk.Style()
    style.theme_use("clam")  # Modern look
    style.configure("Treeview", background="white", foreground="black", rowheight=25, fieldbackground="white")
    style.configure("Treeview.Heading", font=("Arial", 11, "bold"), background="#007bff", foreground="white")
    style.map("Treeview", background=[("selected", "#007bff")])

    # Create Table Frame
    table_frame = tk.Frame(db_window, bg="white")
    table_frame.pack(fill="both", expand=True, padx=10, pady=10)

    # Define Table Columns
    columns = ("ID", "Patient Name", "Med Number", "Visit Date")
    tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)

    # Define Column Headings
    for col in columns:
        tree.heading(col, text=col, anchor="center")
        tree.column(col, width=180, anchor="center")

    # Fetch Data from Database
    session = SessionLocal()
    reports = session.query(MedicalReport).all()

    for index, report in enumerate(reports):
        # Alternate Row Colors for Better Readability
        row_color = "#f9f9f9" if index % 2 == 0 else "#e6e6e6"
        tree.insert("", "end", values=(report.id, report.patient_name, report.med_number, report.visit_date),
                    tags=(row_color,))

    session.close()

    # Apply Row Colors
    tree.tag_configure("#f9f9f9", background="#f9f9f9")  # Light gray
    tree.tag_configure("#e6e6e6", background="#e6e6e6")  # Darker gray

    # Add Scrollbar
    scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)

    # Pack Table and Scrollbar
    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")


# Insert Data Function
def insert_data():
    session = SessionLocal()

    patient_name = patient_name_entry.get()
    birth_date = birth_date_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    doctor_name = doctor_name_entry.get()
    specialization = specialization_entry.get()
    visit_date = visit_date_entry.get()
    assessment = assessment_entry.get("1.0", tk.END).strip()
    diagnosis = diagnosis_entry.get("1.0", tk.END).strip()
    prescription = prescription_entry.get("1.0", tk.END).strip()

    if not patient_name or not birth_date or not phone or not email or not doctor_name or not specialization:
        messagebox.showerror("Error", "Please fill in all required fields.")
        return

    birth_date = format_date(birth_date)
    if not visit_date:
        visit_date = datetime.today().strftime("%m.%d.%Y")
    else:
        visit_date = format_date(visit_date)

    if not birth_date or not visit_date:
        return

    med_number = generate_med_number(session)

    new_report = MedicalReport(
        patient_name=patient_name,
        birth_date=birth_date,
        med_number=med_number,
        phone=phone,
        email=email,
        doctor_name=doctor_name,
        specialization=specialization,
        visit_date=visit_date,
        assessment=assessment,
        diagnosis=diagnosis,
        prescription=prescription
    )

    session.add(new_report)
    session.commit()
    session.close()

    messagebox.showinfo("Success", f"Medical report added!\nGenerated Med Number: {med_number}")

    for entry in entries:
        entry.delete(0, tk.END)
    assessment_entry.delete("1.0", tk.END)
    diagnosis_entry.delete("1.0", tk.END)
    prescription_entry.delete("1.0", tk.END)


# Generate PDF Function
def generate_pdf():
    med_number = med_number_entry.get().strip()  # Remove any spaces

    if not med_number:
        messagebox.showerror("Error", "Please enter a medical number.")
        return

    session = SessionLocal()
    report = session.query(MedicalReport).filter_by(med_number=med_number).first()
    session.close()

    if report:  # If report exists, generate the PDF
        generate_medical_report(med_number)
        messagebox.showinfo("Success", f"PDF report generated for {med_number}")
    else:  # If not found, show error
        messagebox.showerror("Error", "Medical number not found in the database.")


import tkinter as tk

# ✅ Function for Modern Button Styling with Hover Effect
def style_button(button, bg_color, fg_color, hover_bg, hover_fg, width=20, height=2):
    """Applies custom styling to buttons with hover effects."""
    button.configure(
        width=width, height=height, bg=bg_color, fg=fg_color,
        font=("Montserrat", 13, "bold"), bd=0, relief="flat",
        cursor="hand2", activebackground=hover_bg, activeforeground=hover_fg
    )

    # Shadow Effect
    button.configure(highlightthickness=4, highlightbackground="#ccc")

    # Hover Effects
    def on_enter(e):
        button.configure(bg=hover_bg, fg=hover_fg, highlightbackground="#aaa")

    def on_leave(e):
        button.configure(bg=bg_color, fg=fg_color, highlightbackground="#ccc")

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)


# ✅ Create Main Window
root = tk.Tk()
root.title("Medical Report System")

# ✅ Center the Window
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = 870
window_height = 1000
x_position = (screen_width // 2) - (window_width // 2)
y_position = (screen_height // 2) - (window_height // 2)
root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")
root.configure(bg="#f4f4f4")

# ✅ Scrollable Canvas
canvas = tk.Canvas(root, bg="#f4f4f4", highlightthickness=0)
scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)

# ✅ Scrollable Frame
scrollable_frame = tk.Frame(canvas, bg="white", padx=40, pady=20)
scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# ✅ Header
tk.Label(
    scrollable_frame, text="Medical Report System",
    font=("Montserrat", 28, "bold"), fg="#333", bg="white"
).pack(pady=(0, 30))

# ✅ Styling: Two-Column Layout
fields = [
    ("Patient Name:", "patient_name_entry"),
    ("Birth Date (MM DD YYYY):", "birth_date_entry"),
    ("Phone:", "phone_entry"),
    ("Email:", "email_entry"),
    ("Doctor's Name:", "doctor_name_entry"),
    ("Specialization:", "specialization_entry"),
]

entries = []

# ✅ Two-column layout (side by side)
for i in range(0, len(fields), 2):
    row_frame = tk.Frame(scrollable_frame, bg="white")
    row_frame.pack(fill="x", pady=15)

    # Left Column
    left_label, left_var = fields[i]
    tk.Label(row_frame, text=left_label, bg="white", fg="#555", font=("Montserrat", 12, "bold")).grid(row=0, column=0, sticky="w", padx=(0, 10))

    left_entry = tk.Entry(row_frame, width=40, font=("Montserrat", 12), bg="#f8f8f8", bd=2, relief="groove")
    left_entry.grid(row=1, column=0, padx=(0, 10), pady=5, ipadx=5, ipady=10)
    globals()[left_var] = left_entry
    entries.append(left_entry)

    # Right Column (if exists)
    if i + 1 < len(fields):
        right_label, right_var = fields[i + 1]
        tk.Label(row_frame, text=right_label, bg="white", fg="#555", font=("Montserrat", 12, "bold")).grid(row=0, column=1, sticky="w", padx=(10, 0))

        right_entry = tk.Entry(row_frame, width=40, font=("Montserrat", 12), bg="#f8f8f8", bd=2, relief="groove")
        right_entry.grid(row=1, column=1, padx=(10, 0), pady=5, ipadx=5, ipady=10)
        globals()[right_var] = right_entry
        entries.append(right_entry)

# ✅ Centered Visit Date Field
visit_frame = tk.Frame(scrollable_frame, bg="white")
visit_frame.pack(fill="x", pady=30)

tk.Label(visit_frame, text="Visit Date (MM DD YYYY, blank for today):", bg="white", fg="#555", font=("Montserrat", 12, "bold")).pack(anchor="center")

visit_date_entry = tk.Entry(visit_frame, width=40, font=("Montserrat", 12), bg="#f8f8f8", bd=2, relief="groove")
visit_date_entry.pack(pady=5, ipadx=5, ipady=10)
entries.append(visit_date_entry)


def bind_scroll_events(text_area, scrollbar, canvas):
    """Ensures the text area scrolls independently without disabling window scrolling."""

    def scroll_text(event):
        """Scrolls only the text area, not the entire window."""
        if event.delta > 0:
            text_area.yview_scroll(-1, "units")
        else:
            text_area.yview_scroll(1, "units")
        return "break"  # Prevents canvas scrolling

    def enable_canvas_scroll(event):
        """Restores window scrolling when mouse leaves the text area."""
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))

    # Bind mouse wheel events to the text area only when hovering
    text_area.bind("<Enter>", lambda e: text_area.bind_all("<MouseWheel>", scroll_text))
    text_area.bind("<Leave>", lambda e: (text_area.unbind_all("<MouseWheel>"), enable_canvas_scroll(e)))


# ✅ Function to create larger text areas with consistent styling
# ✅ Replace the old function with this scrollable version
def create_scrollable_text_area(label_text, height=6):
    """Creates a scrollable text area with a label and scrollbar."""
    frame = tk.Frame(scrollable_frame, bg="white")
    frame.pack(pady=5, fill="both", expand=True)

    tk.Label(frame, text=label_text, bg="white", fg="#555", font=("Arial", 11)).pack(anchor="w", pady=2)

    # Text Area with Scrollbar
    text_area = tk.Text(frame, height=height, width=65, font=("Arial", 11), bg="#f8f8f8", bd=2, relief="groove",
                        wrap="word")

    scrollbar = tk.Scrollbar(frame, orient="vertical", command=text_area.yview)
    text_area.configure(yscrollcommand=scrollbar.set)

    text_area.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # ✅ Apply independent scrolling without removing window scroll
    bind_scroll_events(text_area, scrollbar, canvas)

    return text_area


# ✅ Larger Text Areas
# ✅ Replace the old fields with the scrollable ones
assessment_entry = create_scrollable_text_area("Assessment:")
diagnosis_entry = create_scrollable_text_area("Diagnosis:")
prescription_entry = create_scrollable_text_area("Prescription:")


# ✅ Frame for horizontally aligned buttons
btn_frame = tk.Frame(scrollable_frame, bg="white")
btn_frame.pack(pady=30)

# ✅ Buttons with Modern Styling
btn1 = tk.Button(btn_frame, text="Generate AI Prescription", command=lambda: generate_ai_prescription())
btn2 = tk.Button(btn_frame, text="Insert Medical Report", command=lambda: insert_data())
btn3 = tk.Button(btn_frame, text="Show Database", command=show_database)

# ✅ Apply CSS-Inspired Styling to Buttons
style_button(btn1, "#17a2b8", "#fff", "#138496", "#ffffff")
style_button(btn2, "#28a745", "#fff", "#218838", "#ffffff")
style_button(btn3, "#ffc107", "#333", "#ff9800", "#000")

# ✅ Arrange Buttons Horizontally
btn1.grid(row=0, column=0, padx=10)
btn2.grid(row=0, column=1, padx=10)
btn3.grid(row=0, column=2, padx=10)

# ✅ Frame for PDF Generation
pdf_frame = tk.Frame(scrollable_frame, bg="white")
pdf_frame.pack(pady=10, fill="x")

# ✅ Medical Number Entry (Centered)
center_frame = tk.Frame(pdf_frame, bg="white")
center_frame.pack(pady=5, anchor="center")

tk.Label(center_frame, text="Enter Medical Number for Report:", bg="white", fg="#555", font=("Montserrat", 12, "bold")).pack(anchor="center")
med_number_entry = tk.Entry(center_frame, width=40, font=("Montserrat", 12), bg="#f8f8f8", bd=2, relief="groove")
med_number_entry.pack(pady=5, ipadx=5, ipady=10)

# ✅ Generate PDF Button
generate_btn = tk.Button(
    pdf_frame, text="Generate PDF",
    command=lambda: generate_pdf() if med_number_entry.get().strip() else messagebox.showwarning("Validation Error", "Please enter a medical number."),
)
style_button(generate_btn, "#007bff", "#fff", "#0056b3", "#ffffff")
generate_btn.pack(pady=10)

# ✅ Smooth Mouse Scrolling
def on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

canvas.bind_all("<MouseWheel>", on_mousewheel)

# ✅ Run the Application
root.mainloop()
