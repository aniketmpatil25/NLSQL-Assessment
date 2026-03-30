import sqlite3
import random
from datetime import datetime, timedelta

conn = sqlite3.connect("clinic.db")
cur = conn.cursor()

cur.executescript("""
DROP TABLE IF EXISTS patients;
DROP TABLE IF EXISTS doctors;
DROP TABLE IF EXISTS appointments;
DROP TABLE IF EXISTS treatments;
DROP TABLE IF EXISTS invoices;

CREATE TABLE patients (
    id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    city TEXT
);

CREATE TABLE doctors (
    id INTEGER PRIMARY KEY,
    name TEXT,
    specialization TEXT
);

CREATE TABLE appointments (
    id INTEGER PRIMARY KEY,
    patient_id INTEGER,
    doctor_id INTEGER,
    appointment_date TEXT,
    status TEXT
);

CREATE TABLE treatments (
    id INTEGER PRIMARY KEY,
    appointment_id INTEGER,
    treatment_name TEXT,
    cost REAL
);

CREATE TABLE invoices (
    id INTEGER PRIMARY KEY,
    patient_id INTEGER,
    total_amount REAL,
    status TEXT
);
""")

cities = ["Mumbai", "Pune", "Delhi", "Bangalore", "Chennai"]
spec = ["Cardiology", "Dermatology", "Orthopedics", "General", "Pediatrics"]

for i in range(1, 201):
    cur.execute("INSERT INTO patients VALUES (?,?,?,?)",
                (i, f"Name{i}", f"Surname{i}", random.choice(cities)))

for i in range(1, 16):
    cur.execute("INSERT INTO doctors VALUES (?,?,?)",
                (i, f"Dr.{i}", random.choice(spec)))

for i in range(1, 501):
    cur.execute("INSERT INTO appointments VALUES (?,?,?,?,?)",
                (i,
                 random.randint(1, 200),
                 random.randint(1, 15),
                 str(datetime.now() - timedelta(days=random.randint(1, 365))),
                 random.choice(["Completed", "Cancelled", "Scheduled", "No-Show"])))

for i in range(1, 351):
    cur.execute("INSERT INTO treatments VALUES (?,?,?,?)",
                (i, random.randint(1, 500), "Procedure", random.randint(50, 5000)))

for i in range(1, 301):
    cur.execute("INSERT INTO invoices VALUES (?,?,?,?)",
                (i,
                 random.randint(1, 200),
                 random.randint(500, 5000),
                 random.choice(["Paid", "Pending", "Overdue"])))

conn.commit()
conn.close()

print("Database created successfully!")