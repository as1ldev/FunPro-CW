"""" strategies is a file containing all strategies as a sepearte file. I will need to open every single file, 
where strategy is hold 
as a function and run a tournament as i understand. """


import json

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
    for i in range(len(strategies)):
        for j in range(i + 1, len(strategies)):
            scr_1, scr_2 = play_match(strategies[i], strategies[j], rounds)
            ranking[i] = ranking.get(i, 0) + scr_1
            ranking[j] = ranking.get(j, 0) + scr_2
    ranking = dict(sorted(ranking.items(), key=lambda x: -x[1]))
    with open("table.json", "a") as f:
        table.json
    return ranking





    

