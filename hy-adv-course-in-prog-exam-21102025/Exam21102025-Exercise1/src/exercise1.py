# Write your solution to exercise 1 here
class Musician:
    def __init__(self, musician: str, instrument: str):
        self.__musician = musician
        self.__instrument = instrument
        self.__experience=0
        pass

    def play(self):
        self.__experience +=1

    def experience(self):
        return self.__experience

    def __str__(self):
        return f"{self.__musician}, instrument: {self.__instrument}. Experience: {self.experience()}"

class Orchestra:
    def __init__(self):
        self.__musicians = []
        self.__played = 0
        pass

    def add_musician(self, musician:Musician):
        self.__musicians.append(musician)
    
    def play(self):
        self.__played += 1
        for musician in self.__musicians:
            musician.play()
    
    def __str__(self):
        total_exp = sum([musician.experience() for musician in self.__musicians])
        average_exp = total_exp/len(self.__musicians) if len(self.__musicians)>0 else 0.0
        return f"Orchestra (played {self.__played} times, average experience of members: {average_exp})\n"+ "\n".join([str(musician) for musician in self.__musicians])

