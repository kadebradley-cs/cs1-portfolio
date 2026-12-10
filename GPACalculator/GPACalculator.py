#GPACalculator.py


"""This program will calculate a student's GPA based off of their grades and credits for different courses.
It will raise ValueError for invalid information."""



class Course:
    """This class uses a constructor that accepts the course name, number of credits, and grade."""
    def __init__(self, name, credit, grade):
        self.name = name
        self.credit = credit
        self.grade = grade
        
        
    # Credit property
    @property 
    def credit(self):
        return self._credit
    @credit.setter 
    def credit(self, credit):
        if credit < 0:
            raise ValueError("Credits must be a positive integer.")
        self._credit = credit
    
    
    # Grade property
    @property 
    def grade(self):
        return self._grade
    @grade.setter 
    def grade(self, grade):
        grade = grade.upper()
        if grade not in ("A","B","C","D","F"):
            raise ValueError("Grades must be A, B, C, D, or F")
        self._grade = grade
    
    def __repr__(self):
        return (f"{self.name.upper()}, {self.grade}, {self.credit} credits")
    
    def getPoints(self):
        if self.grade == "A":
            points = 4 * self.credit
        elif self.grade == "B":
            points = 3 * self.credit
        elif self.grade == "C":
            points = 2 * self.credit
        elif self.grade == "D":
            points = 1 * self.credit
        elif self.grade == "F":
            points = 0 * self.credit
        return points
        
def calculateGPA(courses):
    totalPoints = 0
    total Credits = 0

    for course in courses:
        totalPoints += course.getPoints()
        totalCredits += course.credit
    return totalPoints / totalCredits
def main():
    courses = []

    numCourses = int(input("How many courses did you take?"))
    if numCourses <= 0:
        raise ValueError("Number of courses must be a positive integer."))
    for i in range(1, numCourses + 1):
        name = input(f"What is the name of the course {i}?")
        grade = input("What grade did you get?")
        grade = grade.upper()
        if grade not in ("A", "B", "C", "D","F"):
            raise ValueError("Grade must be A, B, C, D, or F")
        credit = int(input(f"How many credits is course {i}.")
        course = Course(name, credit, grade)
        courses.append(course)
        print(course)
    print("\nYour grades in order are:")
    grades = [course.grade for course in courses]
    gradeOrder = {"A": 1, "B": 2, "C": 3, "D": 4, "F": 5}
    grades.sort(key = lambda grade: gradeOrder[grade])
    for grade in grades:
        print(grade)
    gpa = calculateGPA(courses)
    print(f"\nYour GPA is: {gpa:.3f}")
        
    
    
    
