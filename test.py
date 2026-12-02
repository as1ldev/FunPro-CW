from main import run_tournament
from engine import payoff, Match, play_match
from strategy_loader import load_strategies
strategies = dict(load_strategies())
rounds = 20
assert payoff("C", "C") == 3, "Both coopertaing should give 3"
assert payoff("C", "D") == 0, "Has to return 0"
assert payoff("D", "C") == 5, "We sefecting against loser"
assert payoff("D", "D") == 1, "both defecting give 1"

m = Match("bandit", strategies["bandit"], "saint", strategies["saint"], 5)
m.play()

assert m.score_a == 25, "Expected score of bandit is 25"
assert m.score_b == 0, "Saint expected to lose badly with 0"
len(m.history_a) == 5, "Should record all rounds"

assert run_tournament(strategies, rounds), "Something went wrong"

print("All tests are passed!")