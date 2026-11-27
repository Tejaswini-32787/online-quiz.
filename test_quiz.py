from quiz import calculate_score, calculate_unanswered


def test_calculate_score():
    assert calculate_score(4, 5) == 4


def test_zero_score():
    assert calculate_score(0, 5) == 0


def test_unanswered():
    assert calculate_unanswered(5, 4) == 1


def test_no_questions():
    assert calculate_score(0, 0) == 0
