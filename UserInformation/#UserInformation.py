#UserInformation.py

"""This program will prompt the user for all pieces of information and then display the user information."""



class UserInformation:
    """UserInformation class will be used to store the user's information."""
    
    def __init__(self, firstname, lastname, street, town, state):
        self.firstname = firstname
        self.lastname = lastname
        self.street = street
        self.town = town
        self.state = state
    
    def DisplayName(self):
        """This method will display the user's name as LAST, FIRST."""
        self.firstname = self.firstname.upper()
        self.lastname = self.lastname.upper()
        print(f"{self.lastname}, {self.firstname}")
    def DisplayAddress(self):
        """This method will display the user's address as 
        ADDRESS,
        TOWN, STATE"""
        self.street = self.street.upper()
        self.town = self.town.upper()
        self.state = self.state.upper()
        print(self.street)
        print(f"{self.town}, {self.state}")
        
counter = 1

resume = input("Enter STOP to end. Pess any key + ENTER to continue.")
resume = resume.upper()
while resume != "STOP":
    
    print(f"User {counter}: ")
    First = input("Enter your first name: ")
    Last = input("Enter your last name: ")
    Street = input("Enter your street address: ")
    Town = input("Enter your town: ")
    State = input("Enter your state: ")
    
    Info = UserInformation(First, Last, Street, Town, State)
    Info.DisplayName()
    Info.DisplayAddress()
    counter += 1
    resume = input("Enter STOP to end. Pess any key + ENTER to continue.")
    resume = resume.upper()