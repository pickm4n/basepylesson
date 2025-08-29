from db_connect import get_connection

def create_tables():
    connection = get_connection()
    cur = connection.cursor()
    cur.execute(""" 
             CREATE TABLE IF NOT EXISTS students (
             id SERIAL PRIMARY KEY,
             name VARCHAR(100) NOT NULL,
             age INT NOT NULL,
             group_name VARCHAR(50));""")
    cur.execute("""
             CREATE TABLE IF NOT EXISTS courses (
             id SERIAL PRIMARY KEY,
             title VARCHAR(100) NOT NULL,
             description TEXT );""")
    cur.execute(""" 
             CREATE TABLE IF NOT EXISTS enrollments (
                student_id INT REFERENCES students(id) ON DELETE CASCADE,
                course_id INT REFERENCES courses(id) ON DELETE CASCADE,
                PRIMARY KEY(student_id, course_id));""")
    connection.commit()
    cur.close()
    connection.close()
    print('Таблицы ГУБАМИ')


if __name__ == "__main__":
    create_tables()
