# Write your solution here
fahrenheit = int(input("Please type in a temperature (F): "))
celcious = 5*(fahrenheit-32)/9
print(f"{fahrenheit} degrees Fahrenheit equals {celcious} degrees Celsius")
if celcious < 0:
    print("Brr! It's cold in here!")
