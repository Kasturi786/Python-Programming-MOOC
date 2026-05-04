# Write your solution here
times_a_week = int(input("How many times a week do you eat at the student cafeteria? "))
lunch_price = float(input("The price of a typical student lunch? "))
spend_money_a_week = float(input("How much money do you spend on groceries in a week? "))

total = times_a_week*lunch_price+spend_money_a_week

print(f"Average food expenditure:\nDaily: {total/7} euros\nWeekly: {total} euros")