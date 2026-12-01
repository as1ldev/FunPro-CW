def strategy(my_moves, their_moves):
    """Cooperates first, then copies your last move."""
    if len(my_moves) == 0:
        return "C"
    else:
        if their_moves[-1] == "C":
            return "C"
        else:
            return "D"