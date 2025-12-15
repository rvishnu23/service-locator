import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

services = [
    ("Ravi Plumbing", "Plumber", "T Nagar", "9876543210", "24x7 plumbing services"),
    ("Kumar Electricals", "Electrician", "Anna Nagar", "9876501234", "Home & office electrical works"),
    ("Suresh Mechanics", "Mechanic", "Velachery", "9988776655", "Two-wheeler & car repair"),
    ("Bright Tutors", "Tutor", "Adyar", "9123456780", "Maths and Science coaching")
]

cursor.executemany("""
INSERT INTO services (service_name, category, area, phone, description)
VALUES (?, ?, ?, ?, ?)
""", services)

conn.commit()
conn.close()

print("Sample data inserted successfully!")
