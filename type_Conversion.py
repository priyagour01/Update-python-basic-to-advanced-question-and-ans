# Type Conversion: Type Conversionka matlab hota h ek data type ko doosre data type se badalna.
# jese string ko number me , number ko string me , integer ko float me 
# jab number ke uper mathematical operation karna hota hai toh conversion zaroori hota h .
# example:
x = "10"   # x is a string
y = int(x)  # Convert string to integer
print(y + 10)
print(y + 5)

# x = "10"
# print(x + 5)   #can only concatenate str (not "int") to str
  
# exape for student
name = str(23)     # Convert number to string
print("My age is " + name)  

# Example of Implicit Conversion:
a = 10        # int
b = 5.5       # float
c = a + b     # result → float automatically
print(c)