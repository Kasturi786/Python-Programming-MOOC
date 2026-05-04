# Write your solution here
import json

class HockeyStatistics:
    count = 0
    def __init__(self):
        self.__data =[]
    
    @property
    def data(self):
        return self.__data

    def read_file(self,file_path: str):
        #file_path = input("file name: ")
        with open(file_path) as file:
            data = file.read()
        
        self.__data = json.loads(data)
    
    '''
    def help(self):
        print("commands:")
        print("0 quit")
        print("1 search for player")
        print("2 teams")
        print("3 countries")
        print("4 players in team")
        print("5 players from country")
        print("6 most points")
        print("7 most goals")
    '''

    def search_for_player(self,name: str):
        required_player = None
        for item in self.__data:
            if item['name']== name:
                required_player = item
                break
        return required_player
    
    def teams(self):
        return sorted({item['team'] for item in self.__data})
    
    def countries(self):
        return sorted({item["nationality"] for item in self.__data})

    def players_in_team(self, team: str):
        return sorted([item for item in self.__data if item['team']==team],key = lambda item: item['goals']+item['assists'],reverse=True)
    
    def players_from_country(self, country: str):
        return sorted([item for item in self.__data if item["nationality"]==country],key = lambda item: item['goals']+item['assists'],reverse=True)

    def most_successful_players_by_points(self, how_many: int):
        return sorted(self.__data, key = lambda item: (item['goals']+item['assists'],item['goals']), reverse=True)[:how_many]
    
    def most_successful_players_by_goals(self, how_many: int):
        return sorted(self.__data, key = lambda item: (-item['goals'],item['games']))[:how_many]
    '''
    def print_player(self,player: dict):
        print(f"{player["name"]:<21}{player["team"]:<5}{player["goals"]:>2} {"+"} {player["assists"]:>2} {"="} {int(player["assists"]) + int(player["goals"]):>3}")
    
    def execute(self):
        self.read_file()
        print()
        while True:
            command = input("command: ")
            if command == "0":
                if (HockeyStatistics.count==0):
                    print(f"read the data of {len(self.__data)} players")
                    self.help()
                    HockeyStatistics.count +=1
                break
            elif command == "1":
                HockeyStatistics.count +=1
                name = input("name: ")
                player = self.search_for_player(name)
                if player is not None:
                    self.print_player(player)
            
            elif command == "2":
                HockeyStatistics.count +=1
                for team in self.teams():
                    print(team)
            
            elif command == "3":
                HockeyStatistics.count +=1
                for country in self.countries():
                    print(country)
                
            elif command == "4":
                HockeyStatistics.count +=1
                team = input("team: ")
                for player in self.players_in_team(team):
                    self.print_player(player)
            
            elif command == "5":
                HockeyStatistics.count +=1
                country = input("country: ")
                for player in self.players_from_country(country):
                    self.print_player(player)
            
            elif command == "6":
                HockeyStatistics.count +=1
                how_many = int(input("how many: "))
                for player in self.most_successful_players_by_points(how_many):
                    self.print_player(player)
            
            elif command == "7":
                HockeyStatistics.count +=1
                how_many = int(input("how many: "))
                for player in self.most_successful_players_by_goals(how_many):
                    self.print_player(player)
            else:
                self.help()
            '''

class HockeyStatisticsApplication:
    def __init__(self):
        self.__hockeystatistics = HockeyStatistics()
        self.__count = 0
    
    def help(self):
        print("commands:")
        print("0 quit")
        print("1 search for player")
        print("2 teams")
        print("3 countries")
        print("4 players in team")
        print("5 players from country")
        print("6 most points")
        print("7 most goals")
    
    def print_player(self,player: dict):
        print(f"{player["name"]:<21}{player["team"]:<5}{player["goals"]:>2} {"+"} {player["assists"]:>2} {"="} {int(player["assists"]) + int(player["goals"]):>3}")

    def execute(self):
        file_path = input("file name: ")
        self.__hockeystatistics.read_file(file_path)
        print()
        while True:
            command = input("command: ")
            if command == "0":
                if (self.__count==0):
                    print(f"read the data of {len(self.__hockeystatistics.data)} players")
                    self.help()
                    self.__count += 1
                break
            elif command == "1":
                self.__count += 1
                name = input("name: ")
                player = self.__hockeystatistics.search_for_player(name)
                if player is not None:
                    self.print_player(player)
                else:
                    print(f"player {name} not found")
            
            elif command == "2":
                self.__count += 1
                for team in self.__hockeystatistics.teams():
                    print(team)
            
            elif command == "3":
                self.__count += 1
                for country in self.__hockeystatistics.countries():
                    print(country)
                
            elif command == "4":
                self.__count += 1
                team = input("team: ")
                for player in self.__hockeystatistics.players_in_team(team):
                    self.print_player(player)
            
            elif command == "5":
                    self.__count += 1
                    country = input("country: ")
                    for player in self.__hockeystatistics.players_from_country(country):
                        self.print_player(player)
            
            elif command == "6":
                try:
                    self.__count +=1
                    how_many = int(input("how many: "))
                    for player in self.__hockeystatistics.most_successful_players_by_points(how_many):
                        self.print_player(player)
                except ValueError:
                    print("erroneous input")
            
            elif command == "7":
                try:
                    self.__count +=1
                    how_many = int(input("how many: "))
                    for player in self.__hockeystatistics.most_successful_players_by_goals(how_many):
                        self.print_player(player)
                except ValueError:
                    print("erroneous input")
            else:
                self.help()


app = HockeyStatisticsApplication()
app.execute()




