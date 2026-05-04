# Write your solution to exercise 3 here
from random import randint
class Fisher:
    def __init__(self, name: str, category: str, fishing_luck: int):
        self.name = name
        self.category = category
        self.fishing_luck = fishing_luck
        self.__fishes_caught_in_time = []
    def get_fish(self):
        fish_species = ["rainbow trout", "trout", "perch", "pike", "bream", "crucian carp"]
        return fish_species[randint(0,len(fish_species)-1)], randint(1,2000)
    
    def fish(self, fishing_time: int):
        #implement using recusion
        # Use the method get_fish to complete this method
        if fishing_time + self.fishing_luck <= 0:
            return []
        
        fishing_time = fishing_time + self.fishing_luck
        self.__fishes_caught_in_time = [self.get_fish()] + self.fish(fishing_time)
        return self.__fishes_caught_in_time
    
    def check_catch(self):
        fish_category = {"Salmon ice fishing":["rainbow trout", "trout"],
                         "Roach ice fishing":["bream", "crucian carp"],
                         "Pier-ice fishing":["bream", "crucian carp","rainbow trout", "trout"]}
        if self.category not in fish_category:
            raise ValueError(f"The rules for {self.category} could not be found.")
        
        category_fish = fish_category[self.category]
        return [fish for fish in self.__fishes_caught_in_time if fish[0] in category_fish]
            
    def biggest_legal_fish(self):
        legal_fishes = self.check_catch()
        if len(legal_fishes) == 0:
            return
        biggest_fish = legal_fishes[0]
        for fish in legal_fishes:
            if fish[1] > biggest_fish[1]:
                biggest_fish = fish
        
        return biggest_fish
    
    def combined_weight(self):
        if len(self.check_catch())<=3:
            return sum([fish[1] for fish in self.check_catch()])
        else:
            return sum([fish[1] for fish in sorted(self.check_catch(), lambda fish: fish[1], reverse=True)[:3]])
    
    def write_result(self):
        combined_weight = self.combined_weight()
        if combined_weight==0:
            return
        biggest_fish = self.biggest_legal_fish()

        with open("statistics.txt", "a") as file:
            file.write(f"{self.name};{self.category};{combined_weight};{biggest_fish}\n")
    
    def __str__(self):
        return f"{self.name}"
    
class IceFishingCompetition:
    def __init__(self, competition_time: int=5):

        if competition_time <= 0:
            self.__competition_time = 5
        else:
            self.__competition_time = competition_time
        
        self.__competition_categories = {"Salmon ice fishing":[],
                                         "Roach ice fishing":[],
                                         "Pier-ice fishing":[]
                                         }

        self.__statistics = []
        self.__competitor_count = 0

    @property
    def statistics(self):
        return self.__statistics
        
    @property
    def competition_time(self):
        return self.__competition_time
        
    @competition_time.setter
    def competition_time(self, competition_time):
        if competition_time <=0:
            raise ValueError(f"competition_time is either 0 or negative.")
        self.__competition_time = competition_time
            

    def sign_up_for_competition(self, fisher: Fisher):
        if fisher.category not in self.__competition_categories:
            print(f"The category wished by competitor {fisher.name} is not held.")  
        else:
            self.__competition_categories[fisher.category].append(fisher)
            self.__competitor_count += 1
            print(f"Competitor {fisher.name} has been registered for {fisher.category}")

    def compete(self):
        print("Let's begin the fishing competition!")
        print(f"Today we have {self.__competitor_count} participants!")
        for category , fishers in self.__competition_categories.items():
            for fisher in fishers:
                print (fisher)
                catch_fish = fisher.fish(self.__competition_time)
                print(catch_fish)
                legal_catch = fisher.check_catch()
                print(legal_catch)
                combined_weight = fisher.combined_weight()
                print(combined_weight)
                biggest_fish = fisher.biggest_legal_fish()
                print(biggest_fish)
                fisher.write_result()
                    
    def load_statistics(self):
        with open("statistics.txt", "r") as file:
            for line in file.readlines():
                self.__statistics.append(line.strip())


if __name__=="__main__":
    Fisher1 = Fisher("Owl", "Salmon ice fishing", -2)
    Fisher2 = Fisher("Tigger", "Ice fishing", -1)    
    Fisher3 = Fisher("Rabbit", "Salmon ice fishing", 132)
    Fisher4 = Fisher("Erkki", "Roach ice fishing", -2)
    Fisher5 = Fisher("Marc", "Pier-ice fishing", -5)
    Fisher6 = Fisher("Eeyore", "Pier-ice fishing", -1)
    Fisher7 = Fisher("Pooh", "Salmon ice fishing", 12)
    Fisher8 = Fisher("Piglet", "Roach ice fishing", -2)
    Fisher9 = Fisher("Kanga", "Pier-ice fishing", -5)
    Fisher10 = Fisher("Roo", "Fishing", -1)
    Fisher11 = Fisher("Christopher", "Roach ice fishing", -10)
    competition = IceFishingCompetition(-1)

    competition.sign_up_for_competition(Fisher1)
    competition.sign_up_for_competition(Fisher2)
    competition.sign_up_for_competition(Fisher3)
    competition.sign_up_for_competition(Fisher4)

    print()
    competition.compete()
    print()

    competition.sign_up_for_competition(Fisher5)
    competition.sign_up_for_competition(Fisher6)
    competition.sign_up_for_competition(Fisher7)
    competition.sign_up_for_competition(Fisher8)
    competition.sign_up_for_competition(Fisher9)
    competition.sign_up_for_competition(Fisher10)
    competition.sign_up_for_competition(Fisher11)

    print()
    competition.competition_time = 12
    competition.compete()

    competition.competition_time = 0