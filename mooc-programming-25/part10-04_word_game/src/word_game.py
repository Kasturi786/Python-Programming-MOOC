# Write your solution here
import random

class WordGame():
    def __init__(self, rounds: int):
        self.wins1 = 0
        self.wins2 = 0
        self.rounds = rounds

    def round_winner(self, player1_word: str, player2_word: str):
        # determine a random winner
        return random.randint(1, 2)

    def play(self):
        print("Word game:")
        for i in range(1, self.rounds+1):
            print(f"round {i}")
            answer1 = input("player1: ")
            answer2 = input("player2: ")

            if self.round_winner(answer1, answer2) == 1:
                self.wins1 += 1
                print("player 1 won")
            elif self.round_winner(answer1, answer2) == 2:
                self.wins2 += 1
                print("player 2 won")
            else:
                pass # it's a tie

        print("game over, wins:")
        print(f"player 1: {self.wins1}")
        print(f"player 2: {self.wins2}")


class LongestWord(WordGame):
    def __init__(self, rounds: int):
        super().__init__(rounds)

    def round_winner(self, player1_word: str, player2_word: str):
        # your code for determining the winner goes here
        return 1 if len(player1_word)>len(player2_word) else 2 if len(player1_word)<len(player2_word) else 0

class MostVowels(WordGame):
    def __init__(self, rounds: int):
        super().__init__(rounds)

    def count_vowels(self, word: str):
        vowels = ['a','e','i','o','u']
        count = 0
        for ch in word.lower():
            if ch in vowels:
                count+=1
        return count

    def round_winner(self, player1_word: str, player2_word: str):
        
        return 1 if self.count_vowels(player1_word)>self.count_vowels(player2_word) else 2 if self.count_vowels(player1_word)<self.count_vowels(player2_word) else 0

class RockPaperScissors(WordGame):
    def __init__(self, rounds: int):
        super().__init__(rounds)
    
    def round_winner(self, player1_word: str, player2_word: str):
        words = ["rock","paper","scissors"]
        if player1_word in words and player2_word in words:
            if player1_word == "rock" and player2_word == "scissors":
                return 1
            elif player2_word == "rock" and player1_word == "scissors":
                return 2
            elif player1_word == "paper" and player2_word == "rock":
                return 1
            elif player1_word == "rock" and player2_word == "paper":
                return 2
            elif player2_word == "paper" and player1_word == "scissors":
                return 1
            elif player1_word == "paper" and player2_word == "scissors":
                return 2

        elif player1_word in words and player2_word not in words:
            return 1
        elif player1_word not in words and player2_word in words:
            return 2
        else:
            return 0



if __name__=='__main__':
    p = LongestWord(3)
    p.play()