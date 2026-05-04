# Write your solution here:
class Series:
    def __init__(self, title: str, seasons: int, genres: list):
        self.title = title
        self.seasons = seasons
        self.genres = genres
        self.ratings = []

    def rate(self, rating: int):
        self.ratings.append(rating)

    def __str__(self):
        if len(self.ratings) > 0:
            return f"{self.title} ({self.seasons} seasons)\ngenres: {', '.join(self.genres)}\n{len(self.ratings)} ratings, average {sum(self.ratings)/len(self.ratings):.1f} points"
        else:
            return f"{self.title} ({self.seasons} seasons)\ngenres: {', '.join(self.genres)}\nno ratings"



def minimum_grade(rating: float, series_list: list):
    minimum_grade = []
    for s in series_list:
        if len(s.ratings)>0:
            if sum(s.ratings)/len(s.ratings)>rating:
                minimum_grade.append(s)
    return minimum_grade

def includes_genre(genre: str, series_list: list):
    return [s for s in series_list if genre in s.genres]



if __name__ == "__main__":
    dexter = Series("Dexter", 8, ["Crime", "Drama", "Mystery", "Thriller"])
    print(dexter)

    dexter = Series("Dexter", 8, ["Crime", "Drama", "Mystery", "Thriller"])
    dexter.rate(4)
    dexter.rate(5)
    dexter.rate(5)
    dexter.rate(3)
    dexter.rate(0)
    print(dexter)


    s1 = Series("Dexter", 8, ["Crime", "Drama", "Mystery", "Thriller"])
    s1.rate(5)

    s2 = Series("South Park", 24, ["Animation", "Comedy"])
    s2.rate(3)

    s3 = Series("Friends", 10, ["Romance", "Comedy"])
    s3.rate(2)

    series_list = [s1, s2, s3]

    print("a minimum grade of 4.5:")
    for series in minimum_grade(4.5, series_list):
        print(series.title)

    print("genre Comedy:")
    for series in includes_genre("Comedy", series_list):
        print(series.title)