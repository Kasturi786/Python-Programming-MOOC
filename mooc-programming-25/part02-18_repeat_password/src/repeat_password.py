# Write your solution here
pwd = input("Password: ")
while True:
    repwd = input("Repeat password: ")
    if pwd == repwd:
        print("User account created!")
        break
    else:
        print("They do not match!")
