def strategy(my_moves, their_moves):
    """Decide the next move from the moves played so far."""
    if len(my_moves) < 2:
        return "C"
    elif 2 <= len(my_moves) <= 6:
            if their_moves[0] == "C" and their_moves[1] == "C":
                return "C"
            elif their_moves[0] == "D" and their_moves[1] == "D":
                return "D"
            else:
                if 3 <= len(their_moves) <= 4:
                    return "D"
                else:
                    return "C"
    elif 7 <= len(their_moves) <= 8:
        return "C"
    else:
        if their_moves[-1] == "C":
            return "C"
        else:
            return "D"