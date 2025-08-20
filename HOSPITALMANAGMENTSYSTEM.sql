CREATE DATABASE HOSPITALDB;

USE HOSPITALDB;

CREATE TABLE Patients (
    PatientID INT PRIMARY KEY IDENTITY,
    Name VARCHAR(100),
    Age INT,
    Gender VARCHAR(10),
    Contact VARCHAR(15),
    Address TEXT
);

SELECT * FROM Patients


CREATE TABLE Doctors (
    DoctorID INT PRIMARY KEY IDENTITY,
    Name VARCHAR(100),
    Specialization VARCHAR(50),
    Contact VARCHAR(15)
);

SELECT * FROM Doctors

CREATE TABLE Appointments (
    AppointmentID INT PRIMARY KEY IDENTITY,
    PatientID INT FOREIGN KEY REFERENCES Patients(PatientID),
    DoctorID INT FOREIGN KEY REFERENCES Doctors(DoctorID),
    AppointmentDate DATE,
    TimeSlot VARCHAR(20)
);
SELECT * FROM Appointments
CREATE TABLE Bills (
    BillID INT PRIMARY KEY IDENTITY,
    PatientID INT FOREIGN KEY REFERENCES Patients(PatientID),
    Amount DECIMAL(10,2),
    BillingDate DATE
);

SELECT * FROM Bills

CREATE TABLE Users (
    UserID INT PRIMARY KEY IDENTITY,
    Username VARCHAR(50) UNIQUE NOT NULL,
    PasswordHash VARCHAR(255) NOT NULL,
    Role VARCHAR(20) NOT NULL  -- e.g., 'Admin', 'Doctor', 'Receptionist'
);

SELECT * FROM Users

CREATE TABLE MedicalRecords (
    RecordID INT PRIMARY KEY IDENTITY,
    PatientID INT FOREIGN KEY REFERENCES Patients(PatientID),
    VisitDate DATE NOT NULL,
    Diagnosis TEXT,
    Prescription TEXT,
    DoctorName VARCHAR(100),
    Notes TEXT
);
SELECT * FROM MedicalRecords
