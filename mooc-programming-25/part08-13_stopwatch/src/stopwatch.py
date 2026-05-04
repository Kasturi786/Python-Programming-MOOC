# Write your solution here:
class Stopwatch:
    def __init__(self):
        self.seconds = 0
        self.minutes = 0
    
    def tick(self):
        self.seconds = self.seconds+1
        if(self.seconds==60):
            self.minutes = self.minutes+1
            self.seconds = 0
        if(self.minutes==60):
            self.minutes = 0
    
    def __str__(self):
        seconds = ''
        minutes = ''
        if self.seconds in range(0,10):
            seconds = "0"+str(self.seconds)
        else:
            seconds = str(self.seconds)
        if self.minutes in range(0,10):
            minutes = "0"+str(self.minutes)
        else:
            minutes = str(self.minutes)
           
        return f"{minutes}:{seconds}"

if __name__ == '__main__':
    watch = Stopwatch()
    for i in range(3600):
      print(watch)
      watch.tick()