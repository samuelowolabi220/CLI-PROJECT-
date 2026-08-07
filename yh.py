import sqlite3
#print ("inported ")

#conn=sqlite3.connect("user.db")
#print("database created ")

conn=sqlite3.connect("user.db")
cursor=conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
Reg_No INTEGER PRIMARY KEY  AUTOINCREMENT,
Name varcher(20),
Course varcher(20),
age intenger
)
""")

conn.commit()
conn.close()
print("users table created ")

conn=sqlite3.connect("user.db")
cursor=conn.cursor()

data=[("adamu", "computer", 89), ("samuel", "law","19")]

cursor.executemany(
  "INSERT INTO STUDENTS (name, course,age)VALUES(?,?,?)",data)
conn.commit()
conn.close()

print("it ok")



conn=sqlite3.connect("user.db")
cursor=conn.cursor()


cursor.execute("select from  students")
records=cursor.fetchall()
print("==REGISTERED STUDEBTS==")
for record in records:
     print(records)

conn.commit()
conn.close()

cursor=conn.cursor()
UPDATE students 


