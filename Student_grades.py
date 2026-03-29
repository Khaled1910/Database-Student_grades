import mysql.connector

conn= mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="",
    auth_plugin="mysql_native_password",
    use_pure=True,
    connection_timeout=5,
    database = "student_grades"
)
cur=conn.cursor(dictionary=True)

cur.execute("""
CREATE TABLE IF NOT EXISTS Students(
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    year INT NOT NULL
);
    """)

cur.execute("""
CREATE TABLE IF NOT EXISTS Courses(
    course_id INT PRIMARY KEY AUTO_INCREMENT,
    course_name VARCHAR(100) NOT NULL,
    credit_hours INT NOT NULL,
    instructor VARCHAR(100) NOT NULL
);
            """)


cur.execute("""
CREATE TABLE IF NOT EXISTS Enrollments(
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    semester VARCHAR(20) NOT NULL,
    grade FLOAT NOT NULL,
    PRIMARY KEY(student_id,course_id),
    FOREIGN KEY (student_id) REFERENCES Students(student_id),
    FOREIGN KEY (course_id) REFERENCES Courses(course_id)
);
            """)

students_data=[
("Ahmed","Mohamed","ahmed.1@gmail.com",3),
("Mohamed","Ahmed","mohamed.2@gmail.com",1),
("Ali","Hassan","ali.3@gmail.com",3),
("Hassan","Ali","hassan.4@gmail.com",2),
("Khaled","Mohamed","khaled.5@gmail.com",4),
('Tamer','Hassan','tamer.12@gmail.com',1),
('Salma','Yasser','salma.13@gmail.com',3),
('Hoda','Fathy','hoda.14@gmail.com',2),
('Amr','Saad','amr.15@gmail.com',4),
("Youssef","Ahmed","youssef.6@gmail.com",4)
]

cur.executemany("INSERT INTO Students(first_name, last_name, email, year) VALUES(%s, %s, %s, %s)",students_data)

courses_data= [
("Database Systems", 3, "Dr.Mahmoud"),
('Algorithms', 4, 'Dr.Hany'),
('Operating Systems', 3, 'Dr.Salma'),
('Computer Networks', 3, 'Dr.Adel'),
('Software Engineering', 4, 'Dr.Mona'),
('Artificial INTelligence', 3, 'Dr.Karim'),
('Data Structures', 4, 'Dr.Yasser'),
('Web Development', 3, 'Dr.Nour'),
('Cyber Security', 3, 'Dr.Tamer'),
('Machine Learning', 3, 'Dr.Amr')
]

cur.executemany("INSERT INTO Courses(course_name, credit_hours, instructor) VALUES(%s, %s, %s)",courses_data)

enrollments_data = [
(1, 1, 'Fall 2025', 85.0),
(1, 2, 'Fall 2025', 78.5),
(2, 2, 'Fall 2025', 92.0),
(2, 3, 'Fall 2025', 88.0),
(3, 1, 'Spring 2026', 74.5),
(3, 4, 'Spring 2026', 81.0),
(4, 3, 'Fall 2025', 69.0),
(4, 5, 'Spring 2026', 75.5),
(5, 5, 'Fall 2025', 90.0),
(5, 6, 'Spring 2026', 87.0),
(6, 6, 'Fall 2025', 72.5),
(6, 7, 'Spring 2026', 80.0),
(7, 7, 'Fall 2025', 88.5),
(7, 8, 'Spring 2026', 91.0),
(8, 8, 'Fall 2025', 77.5),
(8, 9, 'Spring 2026', 84.0),
(9, 9, 'Fall 2025', 93.0),
(9, 10, 'Spring 2026', 89.0),
(10, 10, 'Fall 2025', 82.5),
(10, 1, 'Spring 2026', 79.0)
]

cur.executemany("INSERT INTO Enrollments (student_id, course_id, semester, grade) VALUES(%s, %s, %s, %s)",(enrollments_data))
conn.commit()

print("=== Students ===")
cur.execute("SELECT * FROM Students")
for row in cur.fetchall():
    print(row)

print("\n=== Courses ===")
cur.execute("SELECT * FROM Courses")
for row in cur.fetchall():
    print(row)

print("\n=== Enrollments ===")    
cur.execute("SELECT * FROM enrollments")
for row in cur.fetchall():
    print(row)

print("\n=== Students with Course Names ===")   
cur.execute("""
SELECT 
CONCAT(s.first_name," ",s.last_name) AS full_name,
c.course_name
FROM enrollments e
JOIN students s ON s.student_id = e.student_id
JOIN Courses c ON c.course_id = e.course_id
""")
for row in cur.fetchall():
    print(row)

print("\n=== Students with Courses and Grades ===")
cur.execute("""
SELECT
CONCAT(s.first_name," ",s.last_name) AS full_name,
c.course_name,
e.grade
FROM enrollments e
JOIN students s ON s.student_id = e.student_id
JOIN Courses c ON c.course_id = e.course_id
""")
for row in cur.fetchall():
    print(row)

print("\n=== Number of Students Enrolled per Course ===")
cur.execute("""
SELECT COUNT(e.student_id) AS number_of_students_enrolled,
c.course_name
FROM enrollments e
RIGHT JOIN courses c ON e.course_id = c.course_id
GROUP BY c.course_name
""")
for row in cur.fetchall():
    print(row)

print("\n=== Students with grade > 75 in Course ID 1 ===")
cur.execute("""
SELECT 
CONCAT (s.first_name," ", s.last_name) AS full_name,
e.grade,
c.course_name
FROM enrollments e
JOIN students s ON s.student_id = e.student_id
JOIN courses c ON c.course_id = e.course_id
WHERE e.grade > 75 AND e.course_id = 1
""")
for row in cur.fetchall():
    print(row)

print("\n=== Courses by Dr. Amr ===")
cur.execute("""
SELECT *
FROM courses
WHERE instructor = "Dr. Amr"
""")
for row in cur.fetchall():
    print(row)

print("\n=== Total Credit Hours per Student ===")
cur.execute("""
SELECT 
CONCAT(s.first_name," ",s.last_name) AS full_name,
SUM(c.credit_hours) AS total_hours
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id
GROUP BY s.first_name,s.last_name
ORDER BY total_hours;
""")
for row in cur.fetchall():
    print(row)

print("\n=== Students with grade > 80 in Spring 2026 ===")
cur.execute("""
SELECT
CONCAT(s.first_name," ",s.last_name) AS full_name,
e.semester,
c.course_name,
e.grade
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id= c.course_id
WHERE e.grade > 80 AND semester = "Spring 2026";
""")
for row in cur.fetchall():
    print(row)

cur.execute("""
delete FROM enrollments
WHERE student_id=%s AND grade = %s;
""",(2,88.0))
cur.execute("SELECT * FROM enrollments")
for row in cur.fetchall():
    print(row)
cur.execute("INSERT INTO enrollments(student_id,course_id,semester,grade)VALUES (%s, %s, %s, %s)",(10,2,"Spring 2026",84.5))

print("\n=== Enrollments After Updated ===")
cur.execute("SELECT * FROM enrollments")
for row in cur.fetchall():
    print(row)

print("\n=== Students enrolled in only 1 course ===")
cur.execute("""
SELECT 
CONCAT(s.first_name," ",s.last_name) AS full_name,
COUNT(e.course_id) AS courses_enrolled
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
GROUP BY s.first_name,s.last_name,s.student_id
HAVING COUNT(e.course_id) = 1
""")
for row in cur.fetchall():
    print(row)
conn.commit()
cur.close()
conn.close()