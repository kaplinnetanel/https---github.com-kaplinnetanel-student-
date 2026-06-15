from student_repository import *



def creat_student(id, name, age, course, email, status):
    try:
        student = get_sttudent_by_id(id)
        if student is None:
            creat_new_student(id, name, age, course, email, status)
            return "התלמיד נוסף בהצלחה"
        else:
            return f"שגיאה: תלמיד עם ID {id} כבר קיים במערכת"
    except Exception as e:
        return f"שגיאה במערכת: {e}"
    
def all_student():
    try:
        all_student = get_all_stusent()
        if all_student != None:
            return all_student
    except:
        return f"יש שגיאה בנתיב"

def student_id(id):
    try:                
        student = get_sttudent_by_id(id)
        if student is None:
            return student
    except:
        return f"לא נמצא{id}"
    
def update_n(id:int,name:str):
    try:
        student = get_sttudent_by_id(id)
        if student:
            update_name(id,name)
            return f"The student's name has changed.{name}"
        return "שגיאה: התלמיד לא נמצא"
    except Exception as e:
        return f"שגיאה: {e}ן ה id  שנשלח"

def delete(id:int):        
    try:    
        if get_sttudent_by_id(id):
            delete_student(id)
            return "the student delete"
        return "התלמיד לא קיין ה id  שנשלח"
    except Exception as e:
        return f"שגיאה: {e}"
    
    
def count():
    try:   
        number = count_student()
        if number is None:
            return number
    except:
        "קיימת שגיאה"