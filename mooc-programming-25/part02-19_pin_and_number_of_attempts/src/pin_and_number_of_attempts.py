# Write your solution here
PIN = 4321
attempts = 0
while True:
    attempts += 1
    if PIN == int(input("PIN: ")):
        if attempts == 1:
            print("Correct! It only took you one single attempt!")
        else:
            print(f"Correct! It took you {attempts} attempts")
        break
    else:
        print("Wrong")
