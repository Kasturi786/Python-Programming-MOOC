# Write your solution here
students = int(input("How many students on the course? "))
size = int(input("Desired group size? "))

groups = 0
if students%size>0:
    groups = students//size + 1
else:
    groups = students//size

print(f"Number of groups formed: {groups}")
