def strategy(my_moves, their_moves):
    """Probe with C, D, C, C. If the opponent punished it (defected at any
    point during the probe), play Mirror from then on; otherwise defect forever."""
    probe = ["C", "D", "C", "C"]
    round_number = len(my_moves)
    if round_number < len(probe):
        return probe[round_number]
    if "D" in their_moves[:len(probe)]:
        return their_moves[-1]          # Mirror: copy their last move
    return "D"