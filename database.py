import sqlite3


def create_database():
    connection = sqlite3.connect("smartserve.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS providers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            service TEXT NOT NULL,
            location TEXT NOT NULL,
            rating REAL,
            price INTEGER,
            phone TEXT
        )
    """)

    providers = [
        ("Rahul AC Services", "AC Repair", "Greater Noida", 4.7, 299, "9876543210"),
        ("CoolCare Services", "AC Repair", "Noida", 4.5, 349, "9876543211"),
        ("FastFix Appliances", "Refrigerator Repair", "Greater Noida", 4.6, 399, "9876543212"),
        ("HomeTech Solutions", "Washing Machine Repair", "Greater Noida", 4.4, 299, "9876543213"),
        ("Laptop Care", "Laptop Repair", "Noida", 4.8, 249, "9876543214"),
        ("Sharma Plumbing", "Plumbing", "Greater Noida", 4.5, 199, "9876543215"),
        ("PowerFix Electricians", "Electrical Repair", "Greater Noida", 4.7, 199, "9876543216")
    ]

    cursor.execute("SELECT COUNT(*) FROM providers")
    count = cursor.fetchone()[0]

    if count == 0:
        cursor.executemany("""
            INSERT INTO providers
            (name, service, location, rating, price, phone)
            VALUES (?, ?, ?, ?, ?, ?)
        """, providers)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_database()
    print("SmartServe database created successfully!")
