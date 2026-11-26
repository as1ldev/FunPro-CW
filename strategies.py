import random

def saint(my_moves, their_moves):
    """Always cooperates."""
    return "C"

def bandit(my_moves, their_moves):
    """Always defects"""
    return "D"

def mirror(my_moves, their_moves):
    """Cooperates first, then copies your last move."""
    if len(my_moves) == 0:
        return "C"
    else:
        if their_moves[-1] == "C":
            return "C"
        else:
            return "D"

def grudge(my_moves, their_moves):
    """Cooperates until betrayed once, then defects forever."""
    if "D" in their_moves:
        return "D"
    else:
        return "C"

def coin(my_moves, their_moves):
    """Chooses C or D with equal probability, using random."""
    return random.choice(["C", "D"])

