# Lab 04 Exercise 2: Judges' Final Score
def calculate_final_score(scores):
    if len(scores) < 3:
        return 0
    
    total = sum(scores) - max(scores) - min(scores)
    return total / (len(scores) - 2)
