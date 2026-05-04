# Write your solution here
def prime_numbers():
    number = 2 
    while(True):
        factor=0
        for i in range(1,int(number/2)+1):
            if number%i==0:
                factor+=1

        if factor==1:
            yield number
        
        number+=1

        




