#Database File

import sqlite3

connection = sqlite3.connect('company.db')
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER,
        department TEXT,
        salary INTEGER
    );
 """)

cursor.execute('DELETE from employees')

cursor.execute("""
INSERT into employees VALUES
        (1, 'Alice', 25, 'HR', 30000),
        (2, 'Dev', 28, 'SM', 40000),
        (3, 'Rahul', 30, 'Logistic', 50000),
        (4, 'Rohit', 21, 'DS', 60000),
        (5, 'Ravi', 28, 'QA', 70000)
        ;            
""")

connection.commit()
connection.close()
print('Database created')


