# Write your solution to exercise 3 here
import random
class Dice:
    def __init__(self, number_of_side : int = 6):
        self.__nside = number_of_side
    
    def roll_dice(self, nroll: int):
        return [random.randint(1,self.__nside) for i in range(nroll)]
    
    def __str__(self):
        return f"{self.__nside}-sided dice"

class DiceGame:
    def __init__(self, dice: Dice):
        self.__dice = dice
    
    def roll_once(self):
        output = sorted([self.__dice.roll_dice(1)[0] for i in range(5)])
        all_equal = len(set(output)) == 1
        if all_equal:
            print("Yatzy")
        else:
            print(f"Rolled 5 dice and got {output[0]}, {output[1]}, {output[2]}, {output[3]}, {output[4]}")
    
    def roll_five_of_a_kind(self):
        rolls = 0
        while True:
            output = sorted([self.__dice.roll_dice(1)[0] for i in range(5)])
            all_equal = len(set(output)) == 1
            rolls+=1
            if all_equal:
                break
        
        print(f"It took {rolls} rolls to get five of a kind")
    
    def __str__(self):
        return f"The goal of the game is to roll the dice and get 5 of the same number. Using {self.__dice}."


if __name__ == '__main__':
    six_sided_dice = Dice()
    eight_sided_dice = Dice(8)

    print(six_sided_dice)
    print(eight_sided_dice)

    dice_roll = six_sided_dice.roll_dice(5)
    print(dice_roll)

    second_dice_roll = eight_sided_dice.roll_dice(2)
    print(second_dice_roll)

    six_sided_dice = Dice()
    game = DiceGame(six_sided_dice)

    print(game)

    game.roll_once()
    game.roll_once()
    game.roll_once()
    game.roll_once()

    game.roll_five_of_a_kind()

    difficult_game = DiceGame(Dice(10))
    difficult_game.roll_five_of_a_kind()

    easy_game = DiceGame(Dice(1))
    easy_game.roll_once()
    easy_game.roll_once()
    easy_game.roll_once()
    easy_game.roll_once()
