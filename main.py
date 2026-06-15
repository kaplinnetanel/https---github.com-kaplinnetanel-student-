from db import creat_table
from student_service import *

creat_table()
def main():
    while True:
        print("\n--- מערכת ניהול תלמידים ---")
        print("1. הוספת תלמיד")
        print("2. הצגת כל התלמידים")
        print("3. חיפוש תלמיד לפי ID")
        print("4. עדכון שם תלמיד")
        print("5. מחיקת תלמיד")
        print("6. ספירת תלמידים")
        print("0. יציאה")

        choice = input("בחר פעולה: ")

        if choice == '1':
            id = int(input("dff"))
            name = input("הכנס שם: ")
            age = int(input("הכנס גיל: "))
            course = input("הכנס קורס: ")
            email = input("הכנס אימייל: ")
            print(creat_student(id,name, age, course, email, 'active'))
            
        elif choice == '2':
            print(all_student())
            
        elif choice == '3':
            id = int(input("הכנס ID לחיפוש: "))
            print(student_id(id))
            
        elif choice == '4':
            id = int(input("הכנס ID לעדכון: "))
            name = input("הכנס שם חדש: ")
            print(update_n(id, name))
            
        elif choice == '5':
            id = int(input("הכנס ID למחיקה: "))
            print(delete(id))
            
        elif choice == '6':
            print(count())
            
        elif choice == '0':
            print("להתראות!")
            break
        else:
            print("בחירה לא תקינה, נסה שוב.")

if __name__ == "__main__":
    main()