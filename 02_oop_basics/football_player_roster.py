class Player:
    competition_year = 2025
    player_count = 0

    def __init__(self, name, number, team, jersey, country):
        self.name = name
        self.number = number
        self.team = team
        self.jersey = jersey
        self.country = country

        Player.player_count += 1

    def describe(self):
        print("Player:", self.name)
        print("Number:", self.number)
        print("Team:", self.team)
        print("Jersey:", self.jersey)
        print("Country:", self.country)
        print()


player1 = Player("Alex Morgan", 1, "Blue United", 10, "Country A")
player2 = Player("Daniel Smith", 2, "Red City", 7, "Country B")
player3 = Player("Ryan Wilson", 3, "Green FC", 9, "Country C")


players = [player1, player2, player3]

for player in players:
    player.describe()

print("Total Players:", Player.player_count)
print("Competition Year:", Player.competition_year)
