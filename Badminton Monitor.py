#Hung Doan - Introduction to Programming Project ( 1 sp )
#Student ID: 2509956
#Email: khdoan@utu.fi
#Badminton Player Monitor
#This is a basic tracking app for badminton players to record their victories, defeats and save their data.
#The player is stored as a dict, and each has a list of matches.
#It has every requirement for the 1 sp project.

import json
import os  

class Match:
    def __init__(self, opponent, won, score):
        self.opponent = opponent
        self.won = won 
        self.score = score  

class Player:
    def __init__(self, name, age, skill_level):
        self.name = name
        self.age = age
        self.skill_level = skill_level  
        self.matches = []  

    def add_match(self, opponent, won, score):
        match = Match(opponent, won, score)
        self.matches.append(match)

    def collect_stats(self):
        wins = sum(1 for z in self.matches if z.won)
        losses = len(self.matches) - wins
        return f"Wins: {wins}, losses: {losses}, total matches: {len(self.matches)}"

    def to_dict(self):
        return {
            'name': self.name,
            'age': self.age,
            'skill_level': self.skill_level,
            'matches': [
                {'opponent': z.opponent, 'won': z.won, 'score': z.score}
                for z in self.matches
            ]
        }

    @classmethod
    def from_dict(cls, data):
        player = cls(data['name'], data['age'], data['skill_level'])
        for match_data in data['matches']:
            player.add_match(match_data['opponent'], match_data['won'], match_data['score'])
        return player

class BadmintonMonitor:
    def __init__(self, filename='badminton_players.json'):
        self.filename = filename
        self.players = {}  
        self.load_data()

    def add_player(self, name, age, skill_level):
        if name in self.players:
            raise ValueError(f"Player '{name}' already existed.")
        if not isinstance(age, int) or age <= 0:
            raise ValueError("Age must be greater than 0.")
        if skill_level not in ['beginner', 'intermediate', 'advanced', 'professional']:
            raise ValueError("Skill level is invalid, please type again.")
        player = Player(name, age, skill_level)
        self.players[name] = player
        print(f"Added player: {name}")

    def remove_player(self, name):
        if name not in self.players:
            raise ValueError(f"Player '{name}' not found.")
        del self.players[name]
        print(f"Removed player: {name}")

    def record_match(self, player_name, opponent, won, score):
        if player_name not in self.players:
            raise ValueError(f"Player '{player_name}' not found.")
        self.players[player_name].add_match(opponent, won, score)
        print(f"Recorded match for {player_name} against {opponent}")

    def view_player_stats(self, name):
        if name not in self.players:
            raise ValueError(f"Player '{name}' not found.")
        player = self.players[name]
        stats = player.collect_stats()
        info = f"Name: {player.name}, Age: {player.age}, Skill: {player.skill_level}\n{stats}"
        if player.matches:
            info += "\nMatch History:"
            for y, z in enumerate(player.matches, 1):
                result = "Won" if z.won else "Lost"
                info += f"\n{y}. vs {z.opponent}: {result} ({z.score})"
        return info

    def list_all_players(self):
        if not self.players:
            return "No players in the monitor."
        result = []
        for name, player in self.players.items():
            stats = player.collect_stats()
            result.append(f"{name} ({player.skill_level}): {stats}")
        return "\n".join(result)

    def load_data(self):
        if not os.path.exists(self.filename):
            print(f"Start collecting data.")
            return
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                for player_data in data:
                    player = Player.from_dict(player_data)
                    self.players[player.name] = player
            print(f"Loaded {len(self.players)} players.")
        except json.JSONDecodeError:
            print("Start over.")
            self.players = {}
        except Exception as e:
            print(f"Error loading: {e}")
            self.players = {}

    def save_data(self):
        try:
            data = [player.to_dict() for player in self.players.values()]
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=2)  
            print("Data saved successfully.")
        except Exception as e:
            print(f"Error while saving: {e}")

def find_win_streak(player, streak=0):
    if not player.matches:
        return streak
    last_match = player.matches[-1]
    if last_match.won:
        temp_player = Player(player.name, player.age, player.skill_level)
        temp_player.matches = player.matches[:-1]
        return find_win_streak(temp_player, streak + 1)
    else:
        return streak

def main():
    monitor = BadmintonMonitor()

    while True:
        print("\nBadminton Monitor Menu:")
        print("1. Add a new player")
        print("2. Remove a player")
        print("3. Record a match")
        print("4. View player stats")
        print("5. List all players")
        print("6. Check win streak")
        print("7. Save and exit")
        # print("7. Check win streak")  # commented out, maybe add later

        choice = input("Choose an option: ").strip()

        try:
            if choice == '1':
                name = input("Player name: ").strip()
                if not name:
                    print("Name is empty.")
                    continue
                while True:
                    try:
                        age_input = input("Age: ").strip()
                        age = int(age_input)
                        if age <= 0:
                            print("Age must be greater than 0. Please type again.")
                            continue
                        break
                    except ValueError:
                        print("Age must be a whole number . Please type again.")
                skill = input("Skill level (beginner/intermediate/advanced/professional): ").strip().lower()
                monitor.add_player(name, age, skill)
            elif choice == '2':
                name = input("Player name to remove: ").strip()
                monitor.remove_player(name)
            elif choice == '3':
                player_name = input("Player name: ").strip()
                opponent = input("Opponent name: ").strip()
                won = input("Did they win? (yes/no): ").strip().lower() == 'yes'
                score = input("Match score: ").strip()
                monitor.record_match(player_name, opponent, won, score)
            elif choice == '4':
                name = input("Player name: ").strip()
                print(monitor.view_player_stats(name))
            elif choice == '5':
                print(monitor.list_all_players())
            elif choice == '6':
                name = input("Player name: ").strip()
                if name not in monitor.players:
                    print(f"Player '{name}' not found.")
                else:
                    player = monitor.players[name]
                    streak = find_win_streak(player)
                    if streak == 0:
                        print(f"{name} has no current win streak.")
                    elif streak == 1:
                        print(f"{name}'s current win streak: 1 win")
                    else:
                        print(f"{name}'s current win streak: {streak} wins")
            elif choice == '7':
                monitor.save_data()
                print("Goodbye!")
                break
            else:
                print("Invalid option, try again.")
        except ValueError as ve:
            print(f"Input error: {ve}")
        except Exception as e:
            print(f"Something went wrong: {e}")

if __name__ == "__main__":
    main()