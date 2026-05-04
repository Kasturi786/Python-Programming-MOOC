import os

FILE = "history.txt"

def load_file():
    if not os.path.exists(FILE):
        with open(FILE, "w") as f:
            pass
        return []
    with open(FILE, "r") as f:
        lines = []
        for line in f.readlines():
            if line.strip():
                lines.append(line.strip())
        return lines

def save_to_file(entry_line):
    with open(FILE, "a") as f:
        f.write(entry_line + "\n")

def clear_file():
    with open(FILE, "w") as f:
        pass

def show_commands():
    print("Commands: ")
    print("0 - end program")
    print("1 - calculate addition (+)")
    print("2 - calculate subtraction (-)")
    print("3 - calculate multiplication (*)")
    print("4 - calculate division (/)")
    print("5 - show history")
    print("6 - empty history")
    print("7 - show commands")

def calculation(op):
    try:
        if op == 1:
            print("Addition (+)")
            a = float(input("Input number: "))
            b = float(input("Input number: "))
            result = a + b
            symbol = "+"
        elif op == 2:
            print("Subtraction (-)")
            a = float(input("Input number: "))
            b = float(input("Input number: "))
            result = a - b
            symbol = "-"
        elif op == 3:
            print("Multiplication (*)")
            a = float(input("Input number: "))
            b = float(input("Input number: "))
            result = a * b
            symbol = "*"
        elif op == 4:
            print("Division (/)")
            a = float(input("Input number: "))
            b = float(input("Input number: "))
            if b == 0:
                print("Error: Division by zero.")
                return
            result = a / b
            symbol = "/"
        else:
            print("Unknown operation.")
            return

        entry_line = f"{a} {symbol} {b} = {result}"
        print(f"Result: {result}")
        save_to_file(entry_line)

    except ValueError:
        print("Invalid input. Please enter the numeric values.")

def execute_calculator():
    history = load_file()
    print("Calculator")
    print(f"{len(history)} calculations in history")
    show_commands()

    while True:
        command = input("Select command: ").strip()
        if not command.isdigit():
            print("Invalid command.")
            continue

        cmd = int(command)

        if cmd == 0:
            print("Shutting down program...")
            break
        elif cmd == 1:
            calculation(1)
        elif cmd == 2:
            calculation(2)
        elif cmd == 3:
            calculation(3)
        elif cmd == 4:
            calculation(4)
        elif cmd == 5:
            history = load_file()
            if not history:
                print("No history available.")
            else:
                print(f"{len(history)} calculations in history:")
                for h in history:
                    print("", h)
        elif cmd == 6:
            clear_file()
            print("History cleared.")
        elif cmd == 7:
            show_commands()
        else:
            print("Invalid command. Type 7 to show available commands.")

if __name__ == "__main__":
    execute_calculator()
