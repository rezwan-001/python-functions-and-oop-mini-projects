
class Doctor:
    def __init__(self, name, department):
        self.name = name
        self.department = department

class Patient:
    def __init__(self, name, age, condition):
        self.name = name
        self.age = age
        self.condition = condition


# Example doctor records
doctor1 = Doctor("James Wilson", "Cardiology")
doctor2 = Doctor("Sarah Miller", "Neurology")
doctor3 = Doctor("David Brown", "Orthopaedics")

# Example patient records
patient1 = Patient("John Smith", 35, "Heart Condition")
patient2 = Patient("Emma Davis", 42, "Migraine")
patient3 = Patient("Michael Lee", 28, "Knee Injury")


doctors = [doctor1, doctor2, doctor3]
patients = [patient1, patient2, patient3]

print("HOSPITAL DOCTOR RECORDS")

for doctor in doctors:
    print(doctor.name, "-", doctor.department)

print("\nHOSPITAL PATIENT RECORDS")

for patient in patients:
    print(patient.name, "-", patient.age, "-", patient.condition)
