class ClimbingRoute:
    def __init__(self, name: str, length: int, grade: str):
        self.name = name
        self.length = length
        self.grade = grade

    def __str__(self):
        return f"{self.name}, length {self.length} metres, grade {self.grade}"

# Write your solution herer:
def sort_by_length(routes: list):

    def order_by_length(route: ClimbingRoute):
        return route.length
    
    return sorted(routes,key=order_by_length,reverse=True)

def sort_by_difficulty(routes: list):
    def grade_to_value(grade):
        
        font_grades = [
            "3", "4", "4+", "5", "5+", "6A", "6A+", "6B", "6B+", "6C", "6C+",
            "7A", "7A+", "7B", "7B+", "7C", "7C+", "8A", "8A+", "8B", "8B+",
            "8C", "8C+", "9A", "9A+"
        ]
        return font_grades.index(grade)
        


    return sorted(routes, key=lambda r: (grade_to_value(r.grade),r.length),reverse=True)

