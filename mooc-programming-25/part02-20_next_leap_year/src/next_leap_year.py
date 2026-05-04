# Write your solution here
year_old = int(input("Year: "))
year = year_old
while True:
    year += 1
    if year % 400 == 0 or (year % 100 != 0 and year % 4 == 0):
        break

print(f"The next leap year after {year_old} is {year}")