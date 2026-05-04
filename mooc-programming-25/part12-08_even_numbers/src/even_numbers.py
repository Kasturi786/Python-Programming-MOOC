# Write your solution here
def even_numbers(beginning: int, maximum: int):
    
    beginning = beginning if beginning%2==0 else beginning+1

    while beginning <= maximum:
        yield beginning
        beginning +=2

if __name__=="__main__":
    numbers = even_numbers(2, 10)
    for number in numbers:
        print(number)