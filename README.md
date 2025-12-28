Module 5 - Advanced Python
Assignment: Object Oriented Paython Practice

Objective:
Practice creating Python classes, using object-oriented programming (OOP) concepts, 
and working with common Python data types like lists, tuples, sets, and dictionaries.

6 Parts
1. Class Definition
  - Create a class called Student with the following attributes:
      -- name (string)
      -- email (string)
      -- grades (list of integers)
  - Add the following methods:
      -- add_grade(self, grade): Adds a grade to the grades list.
      -- average_grade(self): Returns the average of all grades.
      -- display_info(self): Prints the student’s name, email, and grades.
3. Working with Objects
  - Create 3 student objects with different names, emails, and initial grades.
  - Add 2 new grades to each student using the add_grade method.
  - Print the information and average grade for each student using display_info.
4. Dictionary & Set Integration
  - Create a dictionary called student_dict that maps each student’s email to their corresponding Student object.
  - Write a function get_student_by_email(email) that retrieves a student object from the dictionary safely using .get().
  - Create a set of all unique grades across all students and print it.
5. Tuple Practice
  - Add a method to the Student class called grades_tuple(self) that returns the grades as a tuple.
  - Demonstrate that tuples are immutable by trying to change a value (catch the exception with try/except and print a message).
6. List Operations
  - Remove the last grade from each student’s grades list using .pop().
  - Access and print the first and last grade for each student.
  - Print the number of grades each student has using len().
7. Bonus
   - Use regular expressions to validate that each student’s email follows the format: name@domain.com.
   - Count how many grades are above 90 across all students.
