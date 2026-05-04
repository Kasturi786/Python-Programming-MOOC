# Write your solution here
def smallest_average(person1: dict, person2: dict, person3: dict):
    person = {}
    avgP1 = person1["result1"]+person1["result2"]+person1["result3"]
    avgP2 = person2["result1"]+person2["result2"]+person2["result3"]
    avgP3 = person3["result1"]+person3["result2"]+person3["result3"]
    if avgP1<avgP2 and avgP1<avgP3:
        person = person1
    elif avgP2<avgP3 and avgP2<avgP1:
        person = person2
    elif avgP3<avgP2 and avgP3<avgP1:
        person = person3
    
    return person

