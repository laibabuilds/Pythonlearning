import sqlite3
conn=sqlite3.connect("sqlite.db")
conn.execute('''
        Create table student (
            st_id INT AUTO_INCREMENT PRIMARY KEY,
            st_name VARCHAR(50),
            st_class VARCHAR(10),
            st_email VARCHAR(30)
        )
    ''')
conn.close()

#select query order by and limit

import sqlite3

conn = sqlite3.connect("sqlite.db")

data = conn.execute("SELECT * FROM student LIMIT 4, 2")

print("STUDENT ID", "STUDENT NAME", "STUDENT CLASS", "STUDENT EMAIL")

for n in data:
    print(n[0], "    ", n[1], "    ", n[2], "    ", n[3])