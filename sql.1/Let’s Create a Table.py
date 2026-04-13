#You are the class monitor of Class 10-D and need to store details of all the students of your class in a single database as instructed by the teacher. You need to follow the given instructions while creating this table in the database.

import sqlite3

conn = sqlite3.connect('SchoolDB.sqlite')
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS Students (
    ID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Age INTEGER NOT NULL,
    Grade TEXT NOT NULL,
    Email TEXT NOT NULL
);''')
print("Table 'Students' created successfully.")
conn.execute('''INSERT INTO Students (Name, Age, Grade, Email) VALUES
    ('Alice Johnson', 15, '10-D', 'alice.johnson@example.com'),
    ('Bob Smith', 16, '11-D', 'bob.smith@example.com'),
    ('Charlie Brown', 14, '9-D', 'charlie.brown@example.com')
''')
conn.commit()
conn.close()