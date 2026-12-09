#UsernameAndPassword.py


"""This program reads in a text file."""

user = []
word = []

with open("usernameandpassword.text", mode = "r") as login: 
    for record in login:
        
        username, password = record.split()
        user += [username]
        word += [password]
        
        
    username = input("Username: ")
    if username not in user:
        print(f"{username} is not found")
        
            
            
            
    if username in user:
        number = user.index(username)
            
        
        password = input("Password: ")
            
        if password != word[number]:
            
            print("Invalid password.")
                    
        else:
            print("Login successful.")
                