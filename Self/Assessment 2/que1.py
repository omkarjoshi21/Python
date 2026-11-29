# Que 1

from grade import calculate
import datetime
import time
import threading

class Student:
    def __init__(self,roll,name,marks):
        self.name=name
        self.roll=roll
        self.marks=marks
        self.admission=datetime.date.today()
    
    def display(self):
        print("Roll No:",self.roll)
        print("Name :",self.name)
        print("Marks:",self.marks)
        print("Admission Date:",self.admission.strftime("%d-%m-%Y"))
    
    def get_marks(self):
        return self.marks

    def set_marks(self):
        try:
            marks=int(input("Enter Student Marks :"))
            if 0<=marks<=100:
                self.marks=marks
                # print("Student Marks :",marks)
            else:
                print("Invalid Marks. Enter marks between 0 to 100")
                  
        except ValueError:
            print("Please Enter a Integer value")
        finally:
            print("Execution completed")

    def report(self):
        print("Report Generation Started...")
        time.sleep(3)
        s1.display()
        print("Report Generation Completed")

s1=Student(101,"Omkar",85)
s2=Student(102,"Yogesh",92)
# print("Student 1 Details:")
# s1.display()
# print("\nStudent 2 Details:")
# s2.display()

# print("Updating Student Marks:\n")
# s1.set_marks(90)
# print("Omkar's Updated Marks:",s1.get_marks())
# # s2.set_marks(95)
# print("Yogesh's Updated Marks:",s2.get_marks())

# print("\nStudent Grades:")
# res1=calculate(s1.marks)
# print("Omkar :", res1)
# res2=calculate(s2.marks)
# print("Yogesh :",res2)

# s1.set_marks()
# print("Updated Marks :", s1.get_marks())

t1=threading.Thread(target=s1.report)
t1.start()
t1.join()

