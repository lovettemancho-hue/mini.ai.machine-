# Piece 1: Bayes' Rule (Updates belief when a clue like "URGENT" appears)
def bayes_spam(p_spam, p_clue_if_spam, p_clue_if_normal):
    p_normal = 1 - p_spam
    total_clue = (p_clue_if_spam * p_spam) + (p_clue_if_normal * p_normal)
    return (p_clue_if_spam * p_spam) / total_clue

# Piece 2: Expectation & Variance (Measures AI average score & stability)
def stability_meter(scores):
    avg = sum(scores) / len(scores)
    variance = sum((x - avg) ** 2 for x in scores) / len(scores)
    return avg, variance

print("P(Spam | URGENT):", round(bayes_spam(0.20, 0.90, 0.10), 2))  # 0.69
print("Bot B (avg, var):", stability_meter([1, 1, 9, 9]))          # (5.0, 16.0)
print("Bot C (avg, var):", stability_meter([3, 3, 7, 7]))          # (5.0, 4.0) 