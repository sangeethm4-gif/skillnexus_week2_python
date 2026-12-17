import csv
import os

if not os.path.exists("students.csv"):
    with open("students.csv","w",newline="")as file:
        writer=csv.writer(file)
        writer.writerow(["Roll number","Name","Marks"])

def add_student():
    roll=input("Enter Roll number: ")
    name=input("Enter name: ")
    marks=input("Enter marks: ")

    with open("students.csv","a",newline="")as file:
        writer=csv.writer(file)
        writer.writerow([roll,name,marks])

    print("Student added successfully!")

def display_student():
    with open("students.csv","r")as file:
        reader=csv.reader(file)
        next(reader)

        print("\n STUDENT DETAILS:")
        for row in reader:
            print("Roll number: ",row[0])
            print("Name: ",row[1])
            print("Marks: ",row[2])
            print("---------------------")

def search_student():
    roll=input("Enter roll number to search: ")

    with open("students.csv","r")as file:
        reader=csv.reader(file)
        next(reader)

        for row in reader:
            if row[0]==roll:
                print("Student found!")
                print("Roll number: ",row[0])
                print("Name: ",row[1])
                print("Marks: ",row[2])
                return
    print("Student not found!")

def delete_student():
        roll=input("Enter roll number to delete: ")
        with open("students.csv","r")as file:
                reader=csv.reader(file)
                rows=list(reader)
        found=False

        with open("students.csv","w",newline="")as file:
                writer=csv.writer(file)
                writer.writerow(rows[0])

                for row in rows[1:]:
                     if row[0]==roll:
                        found=True
                     else:
                          writer.writerow(rows)

        if found:
            print("Student deleted successfully")
        else:
             print("Student not found")

while True:
    print("\n-----STUDENT MANAGEMENT SYSTEM-----")
    print("1. Add student")
    print("2. Display student")
    print("3. Search student")
    print("4. Delete student")
    print("5. Exit")

    choice=input("Enter your choice: ").strip()

    if choice=="1":
         add_student()
    elif choice=="2":
        display_student()
    elif choice=="3":
         search_student()
    elif choice=="4":
         delete_student()
    elif choice=="5":
         print("Thank you")
         break
    else:
         print("Invalid choice! Try again.")
         

                        
                     



