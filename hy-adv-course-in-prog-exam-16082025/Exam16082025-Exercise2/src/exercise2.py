# Write your solution to exercise 2 here
from random import randint
class Fisher:
    count = 0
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
        header = "Name;Competition category;Combined weight;Biggest legal fish"
        if Fisher.count == 0:
            with open("statistics.txt", "w") as file:
                file.write(header+"\n")
            Fisher.count+=1
        with open("statistics.txt", "a") as file:
            file.write(f"{self.name};{self.category};{combined_weight};{biggest_fish}\n")
    
    def __str__(self):
        return f"{self.name}"
    
if __name__=="__main__":
    fisher1 = Fisher("Michelangelo", "Salmon ice fishing", -2)
    fisher2 = Fisher("Donatello", "Ice fishing", -1)

    print("Fish caught by Michelangelo in five hours:",fisher1.fish(5))
    print("Fish caught by Donatello in five hours:",fisher2.fish(5))
    print("Michelangelo's legal fish:",fisher1.check_catch())
    print("Combined weight of Michelangelo's legal fish:",fisher1.combined_weight())
    print("Michelangelo's biggest legal fish:",fisher1.biggest_legal_fish())
    fisher1.write_result()
    fisher2.check_catch()