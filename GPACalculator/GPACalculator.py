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
    
    
    # Grade property
    @property 
    def grade(self):
        return self._grade
    @grade.setter 
    def grade(self, grade):
        grade = grade.upper()
        if grade not in ("A","B","C","D","F"):
            raise ValueError("Grades must be A, B, C, D, or F")
    
    def __repr__(self):
        self.name = self.name.upper()
        return (f"{self.name}, {self.grade}, {self.credit} credits")
    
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
        
    courses = int(input("How many courses did you take? "))
    if courses < 1:
        raise ValueError("Number of courses must be a positive integer")
    
    
    
    counter = 0
    course = []
    grades = []
    for counter in range(course):
        name = input("What is the name of course {counter}? ")
        grade = int(input("What grade did you get? "))
        credit = int(input("How many credits is course {counter}? "))
        grades += grade
        name = name.upper()
        grade = grade.upper()
        
    
    
    
