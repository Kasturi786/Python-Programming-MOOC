# Write your solution here:
from random import randint
def word_generator(characters: str, length: int, amount: int):

    return ("".join([characters[randint(0,len(characters)-1)] for j in range(length)]) for i in range(amount))