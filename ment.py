import sqlite3

# Connect to database
#conn = sqlite3.connect("company.db")

# Create cursor
#cursor = conn.cursor()

# Create table
#cursor.execute("""
#CREATE TABLE IF NOT EXISTS staff(
 #   id INTEGER PRIMARY KEY,
  #  name TEXT,
   # salary REAL
#)
#""")

#conn.commit()
#conn.close()

#print("Database and table created successfully.")




#conn = sqlite3.connect("company.db")
#cursor = conn.cursor()

#cursor.execute("INSERT INTO staff VALUES (4, 'John', 50000)")
#cursor.execute("INSERT INTO staff VALUES (5, 'Mary', 65000)")
#cursor.execute("INSERT INTO staff VALUES (6, 'David', 45000)")

#conn.commit()
#conn.close()

#print("3 staff records inserted successfully.")



conn = sqlite3.connect("company.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM staff")

records = cursor.fetchall()

for record in records:
    print(record)

conn.close()




#conn = sqlite3.connect("company.db")
#cursor = conn.cursor()

#cursor.execute("UPDATE staff SET salary = 70000 WHERE id = 1")

#conn.commit()
#conn.close()

#print("Salary updated successfully.")




#conn = sqlite3.connect("company.db")
#cursor = conn.cursor()

#cursor.execute("DELETE FROM staff WHERE id = 6")

#conn.commit()
#conn.close()

#print("Staff record deleted successfully.")

