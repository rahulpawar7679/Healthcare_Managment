import json
import os
from datetime import datetime


class Patient:
    def __init__(self, patient_id, name, age, gender, contact, medical_history=None):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.contact = contact
        self.medical_history = medical_history if medical_history else []

    def add_medical_record(self, record):
        self.medical_history.append(record)

    def to_dict(self):
        return {
            "patient_id": self.patient_id,
            "name": self.name,
            "age": self.age,
            "gender": self.gender,
            "contact": self.contact,
            "medical_history": self.medical_history,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["patient_id"],
            data["name"],
            data["age"],
            data["gender"],
            data["contact"],
            data.get("medical_history", []),
        )

    def display(self):
        print(f"Patient ID   : {self.patient_id}")
        print(f"Name         : {self.name}")
        print(f"Age          : {self.age}")
        print(f"Gender       : {self.gender}")
        print(f"Contact      : {self.contact}")
        print("Medical History:")
        if self.medical_history:
            for i, record in enumerate(self.medical_history, start=1):
                print(f"  {i}. {record}")
        else:
            print("  No medical history found.")


class Doctor:
    def __init__(self, doctor_id, name, specialization, contact):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.contact = contact

    def to_dict(self):
        return {
            "doctor_id": self.doctor_id,
            "name": self.name,
            "specialization": self.specialization,
            "contact": self.contact,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["doctor_id"],
            data["name"],
            data["specialization"],
            data["contact"],
        )

    def display(self):
        print(f"Doctor ID      : {self.doctor_id}")
        print(f"Name           : {self.name}")
        print(f"Specialization : {self.specialization}")
        print(f"Contact        : {self.contact}")


class Appointment:
    def __init__(self, appointment_id, patient_id, doctor_id, date_time, reason):
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date_time = date_time
        self.reason = reason

    def to_dict(self):
        return {
            "appointment_id": self.appointment_id,
            "patient_id": self.patient_id,
            "doctor_id": self.doctor_id,
            "date_time": self.date_time,
            "reason": self.reason,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["appointment_id"],
            data["patient_id"],
            data["doctor_id"],
            data["date_time"],
            data["reason"],
        )

    def display(self):
        print(f"Appointment ID : {self.appointment_id}")
        print(f"Patient ID     : {self.patient_id}")
        print(f"Doctor ID      : {self.doctor_id}")
        print(f"Date & Time    : {self.date_time}")
        print(f"Reason         : {self.reason}")


class HealthcareManagementSystem:
    def __init__(self):
        self.patients_file = "patients.json"
        self.doctors_file = "doctors.json"
        self.appointments_file = "appointments.json"

        self.patients = {}
        self.doctors = {}
        self.appointments = {}

        self.load_data()

    def save_data(self):
        with open(self.patients_file, "w") as f:
            json.dump({pid: patient.to_dict() for pid, patient in self.patients.items()}, f, indent=4)

        with open(self.doctors_file, "w") as f:
            json.dump({did: doctor.to_dict() for did, doctor in self.doctors.items()}, f, indent=4)

        with open(self.appointments_file, "w") as f:
            json.dump({aid: appointment.to_dict() for aid, appointment in self.appointments.items()}, f, indent=4)

    def load_data(self):
        if os.path.exists(self.patients_file):
            with open(self.patients_file, "r") as f:
                data = json.load(f)
                self.patients = {pid: Patient.from_dict(info) for pid, info in data.items()}

        if os.path.exists(self.doctors_file):
            with open(self.doctors_file, "r") as f:
                data = json.load(f)
                self.doctors = {did: Doctor.from_dict(info) for did, info in data.items()}

        if os.path.exists(self.appointments_file):
            with open(self.appointments_file, "r") as f:
                data = json.load(f)
                self.appointments = {aid: Appointment.from_dict(info) for aid, info in data.items()}

    def add_patient(self):
        patient_id = input("Enter patient ID: ")
        if patient_id in self.patients:
            print("Patient ID already exists.")
            return

        name = input("Enter patient name: ")
        age = int(input("Enter patient age: "))
        gender = input("Enter gender: ")
        contact = input("Enter contact number: ")

        self.patients[patient_id] = Patient(patient_id, name, age, gender, contact)
        self.save_data()
        print("Patient added successfully.")

    def view_patient(self):
        patient_id = input("Enter patient ID to view: ")
        patient = self.patients.get(patient_id)
        if patient:
            patient.display()
        else:
            print("Patient not found.")

    def add_doctor(self):
        doctor_id = input("Enter doctor ID: ")
        if doctor_id in self.doctors:
            print("Doctor ID already exists.")
            return

        name = input("Enter doctor name: ")
        specialization = input("Enter specialization: ")
        contact = input("Enter contact number: ")

        self.doctors[doctor_id] = Doctor(doctor_id, name, specialization, contact)
        self.save_data()
        print("Doctor added successfully.")

    def view_doctor(self):
        doctor_id = input("Enter doctor ID to view: ")
        doctor = self.doctors.get(doctor_id)
        if doctor:
            doctor.display()
        else:
            print("Doctor not found.")

    def book_appointment(self):
        appointment_id = input("Enter appointment ID: ")
        if appointment_id in self.appointments:
            print("Appointment ID already exists.")
            return

        patient_id = input("Enter patient ID: ")
        doctor_id = input("Enter doctor ID: ")

        if patient_id not in self.patients:
            print("Patient ID not found.")
            return

        if doctor_id not in self.doctors:
            print("Doctor ID not found.")
            return

        date_time = input("Enter appointment date and time (YYYY-MM-DD HH:MM): ")
        reason = input("Enter reason for appointment: ")

        try:
            datetime.strptime(date_time, "%Y-%m-%d %H:%M")
        except ValueError:
            print("Invalid date/time format.")
            return

        self.appointments[appointment_id] = Appointment(
            appointment_id, patient_id, doctor_id, date_time, reason
        )
        self.save_data()
        print("Appointment booked successfully.")

    def view_appointment(self):
        appointment_id = input("Enter appointment ID to view: ")
        appointment = self.appointments.get(appointment_id)
        if appointment:
            appointment.display()
        else:
            print("Appointment not found.")

    def add_medical_record(self):
        patient_id = input("Enter patient ID: ")
        patient = self.patients.get(patient_id)
        if patient:
            record = input("Enter medical record/details: ")
            patient.add_medical_record(record)
            self.save_data()
            print("Medical record added successfully.")
        else:
            print("Patient not found.")

    def list_all_patients(self):
        if not self.patients:
            print("No patients found.")
            return
        for patient in self.patients.values():
            print("-" * 40)
            patient.display()

    def list_all_doctors(self):
        if not self.doctors:
            print("No doctors found.")
            return
        for doctor in self.doctors.values():
            print("-" * 40)
            doctor.display()

    def list_all_appointments(self):
        if not self.appointments:
            print("No appointments found.")
            return
        for appointment in self.appointments.values():
            print("-" * 40)
            appointment.display()

    def menu(self):
        while True:
            print("\n===== Healthcare Management System =====")
            print("1. Add Patient")
            print("2. View Patient")
            print("3. Add Doctor")
            print("4. View Doctor")
            print("5. Book Appointment")
            print("6. View Appointment")
            print("7. Add Medical Record")
            print("8. List All Patients")
            print("9. List All Doctors")
            print("10. List All Appointments")
            print("11. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_patient()
            elif choice == "2":
                self.view_patient()
            elif choice == "3":
                self.add_doctor()
            elif choice == "4":
                self.view_doctor()
            elif choice == "5":
                self.book_appointment()
            elif choice == "6":
                self.view_appointment()
            elif choice == "7":
                self.add_medical_record()
            elif choice == "8":
                self.list_all_patients()
            elif choice == "9":
                self.list_all_doctors()
            elif choice == "10":
                self.list_all_appointments()
            elif choice == "11":
                print("Exiting system. Thank you.")
                break
            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    system = HealthcareManagementSystem()
    system.menu()



# python healthcare_management_system.py