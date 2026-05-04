# WRITE YOUR SOLUTION HERE:
class Recording:
    def __init__(self,length: int):
        if length >= 0:
            self.__length = length
        else:
            raise ValueError("The length may not be a negtive integer")
    
    @property
    def length(self):
        return self.__length
    
    @length.setter
    def length(self, length: int):
        if length >=0:
            self.__length = length
        else:
            raise ValueError("The length may not be a negtive integer")
    
