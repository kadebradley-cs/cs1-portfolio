#PayCheck.py



"""This program reads in the number of hours an employee works in a week and
their hourly rate and then outputs their pay."""



hour1 = float(input("How many hours did you work this week?"))
hour2 = hour1 - 40
rate1 = float(input("What is your hour rate?"))
rate2 = 1.5 * rate1
paycheck = hour1 * rate1


   
if rate1 <= 0:
    print("Error: You cannot enter a negative number")

if hour1 <= 0:
    print("Error: You cannot enter a negative number")
if hour1 > 0:
    
    if rate1 > 0:
        
        if hour1 > 40:
            paycheck = hour1 * rate1 + hour2 * rate2
        print("Your paycheck before deductions will be", paycheck)