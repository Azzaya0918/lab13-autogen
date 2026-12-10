import pytest
import calc


@pytest.mark.parametrize(
    "score,expected",
    [
        (0.0, "F"),
        (59.99, "F"),
        (60.0, "D"),
        (69.99, "D"),
        (70.0, "C"),
        (79.99, "C"),
        (80.0, "B"),
        (89.99, "B"),
        (90.0, "A"),
        (100.0, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_valid_and_empty():
    assert calc.gpa([90, 80, 70, 60, 0]) == pytest.approx(2.0)
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "gpa_val,credits,has_violation,expected",
    [
        (3.9, 16, True, 0),
        (3.8, 15, False, 100),
        (3.4, 12, False, 70),
        (3.2, 10, False, 50),
        (2.5, 15, False, 0),
        (2.0, 10, False, 0),
    ],
)
def test_scholarship_rules(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "gpa_val,credits",
    [
        (-0.5, 12),
        (4.5, 12),
        (3.5, -2),
    ],
)
def test_scholarship_invalid_bounds(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_total_score_valid_bounds():
    assert calc.total_score(0, 0, 0, 0, 0) == 0
    assert calc.total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.xfail(
    strict=True,
    reason="calc.py line 54 allows lab up to 50 instead of spec limit 0-40",
)
def test_total_score_lab_over_40_raises():
    with pytest.raises(ValueError):
        calc.total_score(0, 41, 0, 0, 0)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"att": -1, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0},
        {"att": 11, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0},
        {"att": 0, "lab": -1, "quiz1": 0, "quiz2": 0, "exam": 0},
        {"att": 0, "lab": 0, "quiz1": -1, "quiz2": 0, "exam": 0},
        {"att": 0, "lab": 0, "quiz1": 11, "quiz2": 0, "exam": 0},
        {"att": 0, "lab": 0, "quiz1": 0, "quiz2": -1, "exam": 0},
        {"att": 0, "lab": 0, "quiz1": 0, "quiz2": 11, "exam": 0},
        {"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": -1},
        {"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 31},
    ],
)
def test_total_score_invalid_bounds(kwargs):
    with pytest.raises(ValueError):
        calc.total_score(**kwargs)
