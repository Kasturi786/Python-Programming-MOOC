from functools import reduce

class CourseAttempt:
    def __init__(self, course_name: str, grade: int, credits: int):
        self.course_name = course_name
        self.grade = grade
        self.credits = credits

    def __str__(self):
        return f"{self.course_name} ({self.credits} cr) grade {self.grade}"

# Write your solution
def sum_of_all_credits(attempts: list):
    return reduce(lambda reduced_sum, item: reduced_sum + item.credits, attempts,0)

def sum_of_passed_credits(attempts: list):
    return reduce(lambda reduced_sum, item: reduced_sum + item.credits, list(filter(lambda a: a.grade>0, attempts)),0)

def average(attempts: list):
    filtered_attempt = list(filter(lambda a: a.grade>=1, attempts))
    grade_sum = reduce(lambda reduced_sum, item: reduced_sum + item.grade, filtered_attempt,0)
    return grade_sum/len(filtered_attempt)
