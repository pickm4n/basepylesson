from db_connect import get_connection

def get_all_students():
    connection = get_connection()
    cur = connection.cursor()
    cur.execute('SELECT * FROM students;')
    result = cur.fetchall()
    connection.commit()
    cur.close()
    connection.close()
    return result

def get_all_courses():
    connection = get_connection()
    cur = connection.cursor()
    cur.execute('SELECT * FROM courses;')
    result = cur.fetchall()
    connection.commit()
    cur.close()
    connection.close()
    return result

def get_students_by_course(course_title):
    connection = get_connection()
    cur = connection.cursor()
    cur.execute("""SELECT e.name FROM students e JOIN enrollments u ON e.id = u.student_id JOIN courses i ON i.id = u.course_id WHERE i.title = %s;""",(course_title,))
    result = cur.fetchall()
    connection.commit()
    cur.close()
    connection.close()
    return result

def get_how_many_students():
    connection = get_connection()
    cur = connection.cursor()
    cur.execute("""SELECT e.title, COUNT(i.student_id) AS all_students FROM courses e JOIN enrollments i ON e.id = i.student_id GROUP BY e.title;;""")
    result = cur.fetchall()
    connection.commit()
    cur.close()
    connection.close()
    return result

if __name__ == "__main__":
    # print('Вот все петухи', get_all_students())
    # print('Вот все дырявые курсы', get_all_courses())
    print('Все петухи на дырявых курсах', get_students_by_course("Python для начинающих"))
    # print('Распиханые по шконкам пидорасы ДЫРЯВЫЕ', get_how_many_students())
