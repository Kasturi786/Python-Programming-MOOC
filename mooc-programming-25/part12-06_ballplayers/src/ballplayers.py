class BallPlayer:
    def __init__(self, name: str, number: int, goals: int, passes: int, minutes: int):
        self.name = name
        self.number = number
        self.goals = goals
        self.passes = passes
        self.minutes = minutes

    def __str__(self):
        return (f'BallPlayer(name={self.name}, number={self.number}, '
            f'goals={self.goals}, passes={self.passes}, minutes={self.minutes})')


# Write your solution here
def most_goals(team: list):
    sorted_team = sorted(team,key=lambda player:player.goals)
    return sorted_team[-1].name

def most_points(team: list):
    sorted_team = sorted(team,key=lambda player:player.goals+player.passes)
    return sorted_team[-1].name, sorted_team[-1].number

def least_minutes(team: list):
    sorted_team = sorted(team,key=lambda player:player.minutes)
    return sorted_team[0]