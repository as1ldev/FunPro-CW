"""" strategies is a file containing all strategies as a sepearte file. I will need to open every single file, 
where strategy is hold 
as a function and run a tournament as i understand. """


import json
import csv
from strategy_loader import strategies
def menu():
    """Menu."""
    print("1. run a tournament")
    print("2. view the league table")
    print("3. play one match between two chosen strategies")
    print("4. quit")
    try:
        cmd = input("Enter(number): ")
    except:
        print("Enter the correct number!\n")
        print("Choose again")
        cmd = input("Enter(number): ")
    try:
        if 1 <= int(cmd) <= 4:
            if cmd == 1:
                rounds = int(input("Number of rounds: "))
                run_tournament(strategies, rounds)
            elif cmd == 2:
                with open("table.json") as f:
                    reader = json.load(f)
                    for keys, values in reader.items():
                        print(f'{keys:<12}: {values:>5}')
    except:
        print("Something went wrong try again.")
        
def payoff(my_move, their_move):
    """Returns points of one round."""
    if my_move == "C" and their_move == "C":
        return 3
    elif my_move ==  "D" and their_move == "D":
        return 1
    elif my_move == "C" and their_move == "D":
        return 0
    else:
        return 5

def play_match(strategy_a, strategy_b, rounds):
    rounds = int(rounds)
    his_a = []
    score_a = 0
    his_b = []
    score_b = 0
    for i in range(rounds):
        score_a.append(payoff(strategy_a[i], strategy_b[i]))
        his_a.append(strategy_a[i])
        score_b.append(payoff(strategy_b[i], strategy_a[i]))
        his_b.append(strategy_b[i])

    return score_a, score_b

def run_tournament(strategies, rounds):
    """Plays every pairs."""
    #I gotta open the file strategies and make run every strategy play with each other.
    ranking = {}
    rows = []
    strat_names = list(strategies.keys())
    with open("matches.csv", "w", newline="") as f:
        writer = csv.writer(f)  
        writer.writerow(rows)
        writer.writerow(["player_1", "player_2", "moves_a", "moves_b", "score_1", "score_2"]) #should we display history of moves as well?  
        for i in range(len(strat_names)):
            row = ""
            for j in range(i + 1, strat_names):
                scr_1, scr_2 = play_match(strategies[strat_names[i]], strategies[strat_names[j]], rounds)
                ranking[strat_names[i]] = ranking.get(i, 0) + scr_1
                ranking[strat_names[j]] = ranking.get(j, 0) + scr_2
                row += strat_names[i], strat_names[j] #needs to be finished more properly 
    ranking = dict(sorted(ranking.items(), key=lambda x: -x[1]))
    with open("table.json") as f:
        ranking = json.load(f)
    return ranking

class Match:
    def __init__(self, name_a, strategy_a, name_b, strategy_b, rounds):
        self.rounds = int(rounds)
        self.player_a = name_a
        self.player_b = name_b
        self.strategy_a = strategy_a
        self.strategy_b = strategy_b
        self.history_a = []
        self.history_b = []
        self.score_a = 0
        self.score_b = 0
        
    def play(self):
        self.score_a, self.score_b = play_match(self.strategy_a, self.strategy_b, self.rounds)






    

