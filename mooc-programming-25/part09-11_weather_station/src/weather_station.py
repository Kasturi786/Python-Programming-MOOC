# WRITE YOUR SOLUTION HERE:
class WeatherStation:
    def __init__(self, station_name: str):
        self.__station_name = station_name
        self.__observations = list()

    def add_observation(self, observation: str):
        self.__observations.append(observation)

    def latest_observation(self):
        if self.number_of_observations():
            return self.__observations[-1]
        else:
            return ""


    def number_of_observations(self):
        return len(self.__observations)

    def __str__(self):
        return f"{self.__station_name}, {len(self.__observations)} observations"


