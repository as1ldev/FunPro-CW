def strategy(my_moves, their_moves):
    """Like Mirror, but only retaliate after two betrayals in a row."""
    if len(their_moves) >= 2 and their_moves[-1] == "D" and their_moves[-2] == "D":
        return "D"
    return "C"