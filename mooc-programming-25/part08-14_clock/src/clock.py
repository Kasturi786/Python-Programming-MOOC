# Write your solution here:
class Clock:
    def __init__(self,hr,min,sec):
        self.hr = hr
        self.min = min
        self.sec = sec

    def set(self, hr, min, sec=0):
        self.hr = hr
        self.min = min
        self.sec =sec
        
    def tick(self):
        self.sec = self.sec+1
        if(self.sec==60):
            self.min=self.min+1
            self.sec=0
        if(self.min==60):
            self.hr=self.hr+1
            self.min=0
        if(self.hr==24):
            self.hr=0
    
    def __str__(self):
        formatted_hr = f"{self.hr:02}"
        formatted_min = f"{self.min:02}"
        formatted_sec = f"{self.sec:02}"
        return f"{formatted_hr}:{formatted_min}:{formatted_sec}"
    
if __name__ == '__main__':
    clock = Clock(23, 59, 55)
    print(clock)
    clock.tick()
    print(clock)
    clock.tick()
    print(clock)
    clock.tick()
    print(clock)
    clock.tick()
    print(clock)
    clock.tick()
    print(clock)
    clock.tick()
    print(clock)

    clock.set(12, 5)
    print(clock)