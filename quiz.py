def calculate_score(correct, total):
    if total <= 0:
        return 0
    return correct


def calculate_unanswered(total, answered):
    return total - answered


if __name__ == "__main__":
    print("Quiz Score:", calculate_score(4, 5))
    print("Unanswered Questions:", calculate_unanswered(5, 4))
