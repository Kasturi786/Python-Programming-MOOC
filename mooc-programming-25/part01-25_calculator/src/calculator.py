# Write your solution here
num1 = int(input("Number 1: "))
num2 = int(input("Number 2: "))
opt = input("Operation: ")
if opt == "add":
    print(f"{num1} + {num2} = {num1+num2}")
if opt == "subtract":
    print(f"{num1} - {num2} = {num1-num2}")
if opt == "multiply":
    print(f"{num1} * {num2} = {num1*num2}")