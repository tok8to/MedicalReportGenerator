# from database import SessionLocal, MedicalReport
# from datetime import datetime
#
#
# def generate_med_number(session):
#     """Generates a new medical number by incrementing the latest one in the database."""
#     last_report = session.query(MedicalReport).order_by(MedicalReport.id.desc()).first()
#
#     if last_report and last_report.med_number.startswith("MC1"):
#         last_number = int(last_report.med_number[3:])  # Extracts the numeric part
#         new_number = last_number + 1
#     else:
#         new_number = 100000  # Start from MC100000 if no previous record exists
#
#     return f"MC1{new_number}"
#
#
# def format_date(date_str):
#     """Formats the date to MM.DD.YYYY regardless of user input format."""
#     try:
#         # Replace spaces or slashes with dots
#         date_str = date_str.replace(" ", ".").replace("/", ".")
#
#         # Convert to datetime object (MM.DD.YYYY format)
#         date_obj = datetime.strptime(date_str, "%m.%d.%Y")
#         return date_obj.strftime("%m.%d.%Y")  # Return formatted date
#     except ValueError:
#         print("❌ Invalid date format. Please enter the date in MM DD YYYY format (e.g., 12 22 2005).")
#         return None
#
#
# def insert_report():
#     session = SessionLocal()
#
#     patient_name = input("Enter patient name: ")
#
#     birth_date = None
#     while not birth_date:
#         birth_date_input = input("Enter birth date (MM DD YYYY): ")
#         birth_date = format_date(birth_date_input)  # Convert to MM.DD.YYYY
#
#     phone = input("Enter phone number: ")
#     email = input("Enter email: ")
#     doctor_name = input("Enter doctor's name: ")
#     specialization = input("Enter doctor's specialization: ")
#
#     visit_date = input("Enter visit date (MM DD YYYY) (leave blank for today): ")
#     if not visit_date:
#         visit_date = datetime.today().strftime("%m.%d.%Y")  # Default to today's date (MM.DD.YYYY)
#     else:
#         visit_date = format_date(visit_date)  # Convert to MM.DD.YYYY
#
#     assessment = input("Enter medical assessment: ")
#     diagnosis = input("Enter diagnosis: ")
#     prescription = input("Enter prescription details (if any): ")
#
#     med_number = generate_med_number(session)  # Generate unique med number
#
#     new_report = MedicalReport(
#         patient_name=patient_name,
#         birth_date=birth_date,  # Stored in MM.DD.YYYY format
#         med_number=med_number,
#         phone=phone,
#         email=email,
#         doctor_name=doctor_name,
#         specialization=specialization,
#         visit_date=visit_date,  # Stored in MM.DD.YYYY format
#         assessment=assessment,
#         diagnosis=diagnosis,
#         prescription=prescription
#     )
#
#     session.add(new_report)
#     session.commit()
#     session.close()
#
#     print(f"✅ Medical report inserted successfully!\nGenerated Medical Number: {med_number}")
#
#
# if __name__ == "__main__":
#     insert_report()
