print("Welcome to the School Management System!")
print("---------------------------------------")
print("\n")

codeSub = ("Math101", "Phy102", "Chem103", "Eng104", "CS105")

class Person:
    def __init__ (self, name, age, id):
        self._name = name
        self._age = age
        self._id = id

    def Display_method(self):
        print(f"Name: {self._name}")
        print(f"Age: {self._age}")
        print(f"ID: {self._id}")

    @property
    def id(self):
        return self._id

class Student(Person):
    def __init__(self, name, age, id, subject, grade):
        super().__init__(name, age, id)
        # Store grades in a dictionary with subject as key and grade as value
        self._grades = {subject: grade}

    def Add_subject(self, subject):
        if subject not in self._grades:
            self._grades[subject] = 0
    
    def Add_grade(self, subject, grade):
        self._grades[subject] = grade
        
    def get_average_grade(self):
        if not self._grades:
            return 0
        return sum(self._grades.values()) / len(self._grades)

    def Display_method(self):
        super().Display_method()
        print(f"Grades: {self._grades}")

class Teacher(Person):
    def __init__(self, name, age, id, subject):
        super().__init__(name, age, id)
        self._subject = subject

    def Assign_grade(self, student, grade):
        student.Add_grade(self._subject, grade)

    def Display_method(self):
        super().Display_method()
        print(f"Subject: {self._subject}")

class School:
    def __init__(self, name):
        self._name = name
        self._students = []
        self._teachers = []

    def Add_student(self, student):
        self._students.append(student)

    def Remove_student(self, id):
        student = self.Find_student(id)
        if student:
            self._students.remove(student)
            return True
        return False

    def Add_teacher(self, teacher):
        self._teachers.append(teacher)

    def Remove_teacher(self, id):
        teacher = self.Find_teacher(id)
        if teacher:
            self._teachers.remove(teacher)
            return True
        return False

    def Find_student(self, id):
        for student in self._students:
            if student.id == id:
                return student
        return None

    def Find_teacher(self, id):
        for teacher in self._teachers:
            if teacher.id == id:
                return teacher
        return None

    def Show_all_students(self):
        if not self._students:
            print("No students enrolled.")
        for student in self._students:
            student.Display_method()
            print("-" * 20)

    def Show_all_teachers(self):
        if not self._teachers:
            print("No teachers employed.")
        for teacher in self._teachers:
            teacher.Display_method()
            print("-" * 20)

    def Topper_student(self):
        if not self._students:
            return None
            
        topper = self._students[0]
        max_avg = topper.get_average_grade()
        
        for student in self._students:
            avg = student.get_average_grade()
            if avg > max_avg:
                topper = student
                max_avg = avg
        return topper

    
my_school = School(name="We school")

while True:
    print("1. Add Student")
    print("2. Add Teacher")
    print("3. Remove Student")
    print("4. Remove Teacher")
    print("5. Research Student")
    print("6. Research Teacher")
    print("7. Show All Students")
    print("8. Show All Teachers")
    print("9. Topper Student")
    print("10. Exit")
    print("\n")
    
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number.\n")
        continue

    if choice == 1:
        __name = input("Enter name: ")
        __age = int(input("Enter age: "))
        __id = int(input("Enter Id: "))
        __subject = input("Enter subject: ")
        __grade = int(input("Enter grade: "))
        student = Student(__name, __age, __id, __subject, __grade)
        my_school.Add_student(student)
        print("\nStudent added successfully")
        student.Display_method()
        print("\n")

    elif choice == 2:
        __name = input("Enter name: ")
        __age = int(input("Enter age: "))
        __id = int(input("Enter Id: "))
        __subject = input("Enter subject: ")
        teacher = Teacher(__name, __age, __id, __subject)
        my_school.Add_teacher(teacher)
        print("\nTeacher added successfully")
        teacher.Display_method()
        print("\n")

    elif choice == 3:
        __id = int(input("Enter Id: "))
        if my_school.Remove_student(__id):
            print("\nStudent removed successfully\n")
            my_school.Show_all_students()
        else:
            print("\nStudent not found.\n")

    elif choice == 4:
        __id = int(input("Enter Id: "))
        if my_school.Remove_teacher(__id):
            print("\nTeacher removed successfully\n")
            my_school.Show_all_teachers()
        else:
            print("\nTeacher not found.\n")

    elif choice == 5:
        __id = int(input("Enter Id: "))
        student = my_school.Find_student(__id)
        print("\n")
        if student:
            student.Display_method()
        else:
            print("Student not found")
        print("\n")

    elif choice == 6:
        __id = int(input("Enter Id: "))
        teacher = my_school.Find_teacher(__id)
        print("\n")
        if teacher:
            teacher.Display_method()
        else:
            print("Teacher not found")
        print("\n")

    elif choice == 7:
        print("\n--- All Students ---")
        my_school.Show_all_students()
        print("\n")

    elif choice == 8:
        print("\n--- All Teachers ---")
        my_school.Show_all_teachers()
        print("\n")

    elif choice == 9:
        topper = my_school.Topper_student()
        print("\n--- Topper Student ---")
        if topper:
            topper.Display_method()
            print(f"Average Grade: {topper.get_average_grade()}")
        else:
            print("No students available.")
        print("\n")

    elif choice == 10:
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please choose from 1 to 10.\n")