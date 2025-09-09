import sqlite3

# 1️⃣ Connect to database (creates file 'students.db')
connection = sqlite3.connect('students.db')

# 2️⃣ Create a cursor object to execute SQL commands
cursor = connection.cursor()

# 3️⃣ Create table (if not exists)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        marks INTEGER
    )
''')

# 4️⃣ Insert sample data
cursor.execute("INSERT INTO students (name, marks) VALUES (?, ?)", ("Rajeev", 95))
cursor.execute("INSERT INTO students (name, marks) VALUES (?, ?)", ("Arti", 98))

# Commit changes to database
connection.commit()

# 5️⃣ Read and print data
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

print("ID | Name   | Marks")
print("----------------------")
for row in rows:
    print(f"{row[0]}  | {row[1]} | {row[2]}")

# 6️⃣ Close connection
connection.close()
