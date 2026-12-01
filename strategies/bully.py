def strategy(my_moves, their_moves):
    """Defect by default; back down (cooperate) after being punished twice in a row."""
    if len(their_moves) >= 2 and their_moves[-1] == "D" and their_moves[-2] == "D":
        return "C"
    return "D"