# Define all required libraries
from sqlalchemy import create_engine, Column, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import declarative_base, sessionmaker

# Database Setup
DATABASE_URL = "sqlite:///medical_reports.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)

# Define Medical Report Table
class MedicalReport(Base):
    __tablename__ = "medical_reports"

    id = Column(Integer, primary_key=True, index=True)
    patient_name = Column(String, nullable=False)
    birth_date = Column(String, nullable=False)
    med_number = Column(String, unique=True, nullable=False, index=True)  # Ensures unique med numbers
    phone = Column(String, nullable=False)
    email = Column(String, nullable=False)
    doctor_name = Column(String, nullable=False)
    specialization = Column(String, nullable=False)
    visit_date = Column(String, nullable=False)
    assessment = Column(Text, nullable=False)
    diagnosis = Column(Text, nullable=False)
    prescription = Column(Text, nullable=False)

    # Ensuring unique constraint on medical number
    __table_args__ = (UniqueConstraint("med_number", name="uq_med_number"),)

# Create the table if it doesn't exist
Base.metadata.create_all(engine)

# Confirm database setup
if __name__ == "__main__":
    print("✅ Database initialized successfully!")
