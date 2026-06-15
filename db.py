import mysql.connector

def get_connect():
    return mysql.connector.connect(
    host = "localhost",
    port = 3306,
    user = "root",
    password = "1234", 
    database = "m_movies"
   )

def creat_table():
    conn = get_connect()
    cursor = conn.cursor()
    try:
      student = """CREATE TABLE IF NOT EXISTS students (
      id INT PRIMARY KEY,
      name VARCHAR(100) NOT NULL,
      age INT NOT NULL,
      course VARCHAR(100) NOT NULL,
      status VARCHAR(20) DEFAULT 'active',
      email VARCHAR(150) UNIQUE
      );
      """
      cursor.execute(student)
      print("הטבלה נוצרה בהצלחה")
    except:
        ("החיבור נכשל")
    finally:
        conn.commit()
        cursor.close()
        conn.close()
            