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
    """Plays a match between two strategies."""
    rounds = int(rounds)
    his_a = []
    score_a = 0
    his_b = []
    score_b = 0
    for i in range(rounds):
        move_a = strategy_a(his_a, his_b)
        move_b = strategy_b(his_b, his_a)
        score_a += payoff(move_a, move_b)
        score_b += payoff(move_b, move_a)
        his_a.append(move_a)
        his_b.append(move_b)

    return score_a, score_b

class Match:
    def __init__(self, name_a, strategy_a, name_b, strategy_b, rounds= 100):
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
        """Plays a match."""
        self.history_a = []
        self.history_b = []
        self.score_a = 0
        self.score_b = 0
        for i in range(self.rounds):
            move_a = self.strategy_a(self.history_a, self.history_b)
            move_b = self.strategy_b(self.history_b, self.history_a)
            self.score_a += payoff(move_a, move_b)
            self.score_b += payoff(move_b, move_a)
            self.history_a.append(move_a)
            self.history_b.append(move_b)