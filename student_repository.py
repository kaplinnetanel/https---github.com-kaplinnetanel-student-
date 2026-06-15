from db import get_connect
def creat_new_student(id, name, age, course, email, status):
    conn = get_connect()
    cursor = conn.cursor()
    sql = "INSERT INTO students (id, name, age, course, email, status) VALUES (%s, %s, %s, %s, %s, %s);"
    cursor.execute(sql, (id, name, age, course, email, status))
    conn.commit()
    cursor.close()
    conn.close()

def get_all_stusent():
    conn = get_connect()
    cursor = conn.cursor(dictionary=True) 
    cursor.execute("SELECT * FROM students;")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return f"all students : {rows}"

def get_sttudent_by_id(id):
    conn = get_connect()
    cursor = conn.cursor(dictionary=True) 
    sql = "SELECT * FROM students WHERE id = %s;"
    cursor.execute(sql,(id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row

def update_name(id:int,name:str):
    conn = get_connect()
    cursor = conn.cursor()
    sql = """UPDATE students
    SET name = %s
    WHERE id = %s;"""
    cursor.execute(sql,(id,name))
    conn.commit()
    cursor.close()
    conn.close()
    return True

def delete_student(id):
    conn = get_connect()
    cursor = conn.cursor()
    sql = "DELETE FROM students WHERE id = %s;"
    cursor.execute(sql,(id,))
    conn.commit()
    cursor.close()
    conn.close()

def count_student():
    conn = get_connect()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM students;")
    count = cursor.fetchone()
    c_sudent = count[0]
    conn.commit()
    cursor.close()
    conn.close()  
    return f"מספרר נתלמידים הוא {c_sudent}"