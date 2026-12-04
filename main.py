"""" strategies is a file containing all strategies as a sepearte file. I will need to open every single file, 
where strategy is hold 
as a function and run a tournament as i understand. """


import json
import csv
from engine import payoff, play_match, Match
from strategy_loader import load_strategies

strategies = dict(load_strategies())
def menu():
    menu_flag = True
    """Menu."""
    while menu_flag == True:
        print("1. run a tournament")
        print("2. view the league table")
        print("3. play one match between two chosen strategies")
        print("4. quit")
        try:
            cmd = int(input("Enter(number): "))
        except:
            print("Enter the correct number!\n")
            print("Choose again")
            cmd = int(input("Enter(number): "))
        try:
            if 1 <= int(cmd) <= 4:
                if cmd == 1:
                    if len(strategies) < 2:
                        print("Not enough strategies, please add strategies to folder.")
                    else:
                        rounds = int(input("Number of rounds: "))
                        run_tournament(strategies, rounds)
                elif cmd == 2:
                    try:
                        with open("table.json") as f:
                            reader = json.load(f)
                            for keys, values in reader.items():
                                print(f'{keys:<12}: {values:>5}')
                    except FileNotFoundError:
                        print("There is no table yet, play tournament first.")
                    except (json.JSONDecodeError, AttributeError):
                        print("JSON file is corrupt or in the wrond format.")
                elif cmd == 3:
                    player_1 = input("Choose the first player: ")
                    player_2 = input("Choose the second player: ")
                    round_n = int(input("Enter number of rounds(by default 100): "))
                    if round_n < 1 or round_n == "":
                        print("Choose non-negative and non-zero number")
                        round_n = int(input("Enter number of rounds(by default 100): "))
                    try:
                        duel_game = Match(player_1, strategies[player_1],  player_2, strategies[player_2], round_n)
                        duel_game.play()
                        print(f'Results: {player_1} - {duel_game.score_a:<4} {duel_game.score_b:>4} - {player_2}')
                    except KeyError:
                        print("Choose the existent startegy please. Options:")
                        for keys in strategies.keys():
                            print(f'{keys}')
                    except ValueError:
                        print("Please enter valid number.")
                else:
                    menu_flag = False
                    break
        except:
            print("Something went wrong try again.")
        




def run_tournament(strategies, rounds):
    """Plays every pairs."""
    strat_names = list(strategies.keys())
    ranking = {}
    for i in strat_names:
        ranking[i] = 0
    try:
        with open("matches.csv", "w", newline="") as f:
            writer = csv.writer(f)  
            writer.writerow(["player_1", "score_1", "score_2", "player_2", "moves_a", "moves_b"])     
            for i in range(len(strat_names)):
                for j in range(i + 1, len(strat_names)):
                    game = Match(strat_names[i], strategies[strat_names[i]], strat_names[j], strategies[strat_names[j]], rounds)
                    game.play()
                    history_a = "".join(game.history_a)
                    history_b = "".join(game.history_b)
                    row = [strat_names[i], game.score_a, game.score_b, strat_names[j], history_a, history_b]  #still needs to be fixed with his of moves
                    ranking[strat_names[i]] += game.score_a
                    ranking[strat_names[j]] += game.score_b
                    writer.writerow(row)
        ranking = dict(sorted(ranking.items(), key=lambda x: -x[1]))
        with open("table.json", "w") as f:
            json.dump(ranking, f)
        return ranking
    except OSError:
        print("Directory doesn't exist or permission denied.")

if __name__ == "__main__":
    menu()

