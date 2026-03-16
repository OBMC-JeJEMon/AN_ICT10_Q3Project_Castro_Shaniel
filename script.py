from pyscript import document
from js import alert

def checker(event):
    username = document.querySelector("#username").value
    password = document.querySelector("#password").value
    
    if len(username) < 7:
        alert("Username must contain at least 7 characters.")

    elif len(password) < 10:
        alert("Password must be at least 10 characters long.")

    elif not any(char.isalpha() for char in password):
        alert("Password must contain at least one letter.")

    elif not any(char.isdigit() for char in password):
        alert("Password must contain at least one number.")

    else:
        alert("Account Created Successfully!")