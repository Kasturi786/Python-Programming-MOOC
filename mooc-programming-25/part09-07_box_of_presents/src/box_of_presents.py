# WRITE YOUR SOLUTION HERE:
class Present:
    def __init__(self, name: str, weight: int):
        self.name = name
        self.weight = weight

    def __str__(self):
        return f"{self.name} Book ({self.weight})"

class Box:
    def __init__(self):
        self.presents = list()
    
    def add_present(self, present: Present):
        self.presents.append(present)

    def total_weight(self):
        '''
        total_weight = 0
        for present in self.presents:
            total_weight += present.weight

        return total_weight
        '''
        return sum([present.weight for present in self.presents])

   
