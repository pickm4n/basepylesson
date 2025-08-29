from db_connect import get_connection

def seed_data():
    connection = get_connection()
    cur = connection.cursor()

    students = [
        ("Иван Иванов", 20, "Группа A"),
        ("Мария Петрова", 22, "Группа B"),
        ("Алексей Смирнов", 19, "Группа A")
    ]
    cur.executemany("INSERT INTO students (name, age, group_name) VALUES (%s, %s, %s);", students)

    courses = [
        ("Python для начинающих", "Основы Python, переменные, функции"),
        ("Базы данных", "PostgreSQL, SQL-запросы, индексы"),
        ("Веб-разработка", "HTML, CSS, Flask")
    ]
    cur.executemany("INSERT INTO courses (title, description) VALUES (%s, %s);", courses)    
    enrollments = [
        (1, 1), 
        (1, 2),  # Ив
        (2, 2),  # Мар
        (2, 3),  # Мария 
        (3, 1)   # 
    ]
    cur.executemany("INSERT INTO enrollments (student_id, course_id) VALUES (%s, %s);", enrollments)

    connection.commit()
    cur.close()
    connection.close()
    print('Заполнили ГУБАМИ')

if __name__ == "__main__":
    seed_data()




