# Loop Types : Loop ka use code ko bar-bar chalane ke liye kiya jata hai bina repeatedly likhe.
# for Loop: jab repeat hone ki ginti pta ho tab use hota h
# Example 1: Print 0 to 4
# for i in range(5):
#     print(i)

# # Example 2: Print 1 to 10
# for i in range(1, 11):
#     print(i)


# # Example 3: Print Even Numbers
# # Step = 2 (every 2nd number)
# for i in range(2, 21, 2):
#     print(i)

# # Example 4: Print characters of a string
# for ch in "Python":
#     print(ch)

# # Example 5: Loop through a list
# fruits = ["Apple", "Mango", "Banana"]
# for item in fruits:
#     print(item)   


# while Loop :jab bas condition pta ho ginti nhi, tab use hota hai.
# Example 1: Print 1 to 5
i = 1
while i <= 5:
    print(i)
    i += 1 

# Example 2: Countdown
num = 5
while num > 0:
    print(num)
    # num -= 1
    num = num-1

# Example 3: Infinite Loop ()
# while True:
    # print("Hello")  #(Ye kabhi band nahi hoga until manually stopped)

# Example 4: Password Try
password = ""
while password != "1234":
    password = input("Enter password: ")
print("Login Successful!")

# Print Stars Pattern
for i in range(5):
    print("*" * (i + 1))