def percent_funded(goal : float, raised: float)->float:
    if goal <= 0:
        raise ValueError("goal must be greater than zero")
    percent= (raised/goal)*100
    return percent
