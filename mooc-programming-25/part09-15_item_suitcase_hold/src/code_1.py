# Write your solution here:
class Item:
    def __init__(self, name: str, weight: int):
        self.__name = name
        self.__weight = weight
    
    def name(self):
        return self.__name
    
    def weight(self):
        return self.__weight
    
    def __str__(self):
        return f"{self.name()} ({self.weight()} kg)"

class Suitcase:
    def __init__(self, max_weight: int):
        self.__items = []
        self.__max_weight = max_weight
        self.__total_weight = 0

    def add_item(self,item: Item):
        
        if self.__total_weight + item.weight() <= self.__max_weight:
            self.__total_weight += item.weight()
            self.__items.append(item)
    def weight(self):
        return self.__total_weight

    def __str__(self):
        if len(self.__items) == 1:
            return f"{len(self.__items)} item ({self.weight()} kg)"
        else:
            return f"{len(self.__items)} items ({self.weight()} kg)"
    
    def print_items(self):
        for item in self.__items:
            print(item)

    def heaviest_item(self):
        if len(self.__items):
            heaviest_item = self.__items[0]
            for item in self.__items:
                if heaviest_item.weight() < item.weight():
                    heaviest_item = item
            
            return heaviest_item
        
        else:
            return None


class CargoHold:
    def __init__(self, max_weight: int):
        self.__suitcases = []
        self.__max_weight = max_weight
        self.__space = max_weight
    
    def add_suitcase(self, suitcase: Suitcase):
        if self.__space >= suitcase.weight():
             self.__space -= suitcase.weight()
             self.__suitcases.append(suitcase)

    def __str__(self):
        '''
        if len(self.__suitcases) == 1:
            return f"{len(self.__suitcases)} suitcase, space for {self.__space} kg"
        else:
            return f"{len(self.__suitcases)} suitcases, space for {self.__space} kg"
        '''
        result = "suitcase" if len(self.__suitcases) == 1 else "suitcases"
        return f"{len(self.__suitcases)} {result}, space for {self.__space} kg"
    def print_items(self):
        for suitcase in self.__suitcases:
            suitcase.print_items()
