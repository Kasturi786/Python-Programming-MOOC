# Write your solution to exercise 2 here
import random
def breakfast_generator(breakfasts: list):
    
    items =  [[breakfast[0],breakfast[1]] for breakfast in breakfasts]
    while any(item[1]>0 for item in items):

        chosen_item = random.choice([item for item in items if item[1]>0])
        chosen_item[1] -= 1

        yield chosen_item[0]

