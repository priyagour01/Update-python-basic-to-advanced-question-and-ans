# if-else Statement: if-else Statement ek decision making statement hain.
# /ye condition check karta hai 
# agar condition true ho toh = if wala code chalega
# agar condition false ho toh  = else wala code chalega
# example

# age = 18
# if age >= 18:
#     print("Adult")
# else:
#     print("Minor")    

age = int(input("Enter Your Age:"))

if age >= 18:
    print("you are an adult")
else:
    print("you are an minor")


# even / odd
num = int (input("Enter a num:"))

if num % 2 ==0:
    print("Even number:")
else:
    print("odd number")  

# Login Check

password = "12345"

if password == "12345":
    print("Login Successfully!")
else:
    print("Incorrect password!")

# Simple Login System

# Taking password input from user
password = input("Enter your password: ")

# Checking if the password is correct
if password == "1234":
    print("Login Successful")
else:
    print("Incorrect Password Please try again!")

