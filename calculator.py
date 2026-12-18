# A simple calculator

'''
Available operations:
1. Addition 
2. Subtraction
3. Multiplication
4. Division
5. Average
'''

# There are 3 steps to build calculator program
# functions for operations
# user input
# print result

# STEP 1: Create functions
# Function to add two numbers
def add(num1, num2):
    return(num1 + num2)

# Function to subtract two numbers
def subtract(num1, num2):
    return num1 - num2

# Function to multiply two numbers
def multiply(num1, num2):
    return num1 * num2

# Function to divide two numbers
def divide(num1, num2):
    return num1 / num2

# Function to get average of two numbers
def avg(num1, num2):
    return (num1 + num2)/2

# STEP 2: User input
print ("Please select an operation:\n " \
        "1. Addition\n" \
        "2. Subtraction\n" \
        "3. Multiplication\n" \
        "4. Division\n" \
        "5. Average\n")

select = int(input("Select an operation from 1, 2, 3, 4 or 5: "))

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# STEP 3: Print the result
if select == 1:
    print(num1, "+", num2,"=",\
           add(num1, num2) )
elif select == 2:
    print(num1, "-", num2,"=",\
           subtract(num1, num2) )
elif select == 3:
    print(num1, "*", num2,"=",\
           multiply(num1, num2) )
elif select == 4:
    print(num1, "/", num2,"=",\
           divide(num1, num2) )
elif select == 5:
    print("(", num1, "+", num2, ")", "/", "2", "=",\
           avg(num1, num2) )   
else:
    print("ERROR")                 

