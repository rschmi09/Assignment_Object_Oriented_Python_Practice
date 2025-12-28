# Module 5 - Advanced Python
# Assignment: Object Oriented Python Practice

# ---PART 1: CLASS DEFINITION---

class Student:
    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = grades

    def add_grade(self, grade):     # Adds a grade to the 'grades' list
        self.grades.append(grade)
        
    def average_grade(self):        # Returns the average of all grades
        return sum(self.grades) / len(self.grades)

    def display_info(self):         # prints the student's name, email, grades, and grade average
        return (
            f'Name: {self.name}\n' 
            f'Email: {self.email}\n'
            f'Grades: {self.grades}\n'
            f'Grade Average: {self.average_grade():.2f}'
        )   

    # ---PART 4: TUPLE PRACTICE---
    # Method that returns grades as a tuple
    def grades_tuple(self):
        return tuple(self.grades)


# ---PART 2: WORKING WITH OBJECTS---

# Create 3 student Objects
student1 = Student('Amy', 'ALee@yahoo.com', [87, 92, 95])
student2 = Student('Brooke', 'BDearing@gmail.com', [82, 97, 90])
student3 = Student('Charlie', 'CFields@icloud.com', [86, 78, 98])

# Add two new grades for each student
student1.add_grade(97)
student1.add_grade(88)

student2.add_grade(88)
student2.add_grade(92)

student3.add_grade(89)
student3.add_grade(91)

# Print the information and average grade for each student
print(student1.display_info())
print(student2.display_info())
print(student3.display_info())


# ---PART 3: DIRECTORY AND SET INTEGRATION---

# Create a dictionary that maps each student's email to thier corresponding 'Student' object
student_dict = {
    student1.email : student1,
    student2.email : student2,
    student3.email : student3
}

# Write a function that retrieves a student object from the dictionary
# safely using .get()
def get_student_by_email(email):
    return student_dict.get(email)

# Create a set of all unique grades across all students and print
unique_grades = set()

for student in student_dict.values():
    for grade in student.grades:
        unique_grades.add(grade)

print("Unique grades:", unique_grades)


# ---PART 4: TUPLE PRACTICE CONTINUED---
# trying to change a value in the grades_tuple() with try/except and print
grade_dem = student1.grades_tuple()
print('Grades as a tuple:', grade_dem)

try:
    grade_dem[0] = 100      #try to change the first grade to 100

except TypeError:
    print("Values in a tuple cannot be modified, they are immutable.")


# ---PART 5: LIST OPERATIONS---
# Remove the last grade from each student's 'grades' list using '.pop()'
student1.grades.pop()
student2.grades.pop()
student3.grades.pop()

# Access and print the first and last grade for each student
print(f"{student1.name}'s first grade:",student1.grades[0])
print(f"{student1.name}'s last grade:",student1.grades[-1])

print(f"{student2.name}'s first grade:",student2.grades[0])
print(f"{student2.name}'s last grade:",student2.grades[-1])

print(f"{student3.name}'s first grade:",student3.grades[0])
print(f"{student3.name}'s last grade:",student3.grades[-1])

# Print the number of grades each student has using 'len()'
print(f"{student1.name}'s number of grades entered:", len(student1.grades))
print(f"{student2.name}'s number of grades entered:", len(student2.grades))
print(f"{student3.name}'s number of grades entered:", len(student3.grades))


# --- PART 6: BONUS---
# Use regular expressions to validate that each student's email follows
# the format: name@domain.com
import re

# Regex pattern for email validation
pattern = r"^[\w.-]+@[\w-]+\.[a-z]{2,3}$"

valid_email = []

for student in student_dict.values():
    email = student.email
    
    if re.search(pattern, email):
        print(f'{email} is valid')
    else:
        print(f'{email} is invalid')

# Count how many grades are above 90 across all students
count_above_90 = 0

for student in student_dict.values():
    for grade in student.grades:
        if grade > 90:
            count_above_90 += 1

print('Number of grades above 90:', count_above_90)