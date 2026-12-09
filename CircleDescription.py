#Circle Description

"""This program finds the circumference and area of a circle for the user."""


print("My name is Kade Bradley.")

print("My major is Computer Science")

hometown = "I am from Greenup"
print(hometown)
print()

print("I am going to find the circumference and area of a circle for you.\n")

radius =float(input("Enter your circle radius:"))

PI = 3.1415926536

circumference = 2 * PI * radius

area = PI * (radius ** 2)

print("The circumference is", circumference,".")
print("The area is", area, ".")
