import pytest
import calc


@pytest.mark.parametrize(
    "score, expected",
    [(100, "A"), (90, "A"), (89.99, "B"), (80, "B"), (79.99, "C"), (70, "C"),
     (69.99, "D"), (60, "D"), (59.99, "F"), (0, "F")],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101, 1000])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_mixed():
    assert calc.gpa([95, 85, 75, 65, 55]) == pytest.approx(2.0)


def test_gpa_single():
    assert calc.gpa([100]) == 4
    assert calc.gpa([0]) == 0


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_gpa_invalid_score_raises():
    with pytest.raises(ValueError):
        calc.gpa([90, 101])


@pytest.mark.parametrize(
    "g, c, v, expected",
    [
        (4.0, 15, False, 100), (3.8, 15, False, 100),
        (3.8, 14, False, 70), (3.79, 20, False, 70),
        (3.4, 12, False, 70), (3.4, 11, False, 50),
        (3.0, 0, False, 50), (2.99, 30, False, 0),
        (0, 0, False, 0), (4.0, 20, True, 0),
    ],
)
def test_scholarship_tiers(g, c, v, expected):
    assert calc.scholarship(g, c, v) == expected


@pytest.mark.parametrize("g, c", [(-0.1, 10), (4.1, 10), (3.0, -1)])
def test_scholarship_invalid_raises(g, c):
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


def test_total_score_sum():
    assert calc.total_score(10, 40, 10, 10, 30) == 100
    assert calc.total_score(0, 0, 0, 0, 0) == 0
    assert calc.total_score(5, 20, 5, 5, 15) == 50


@pytest.mark.parametrize(
    "kwargs",
    [
        dict(att=-1, lab=0, quiz1=0, quiz2=0, exam=0),
        dict(att=11, lab=0, quiz1=0, quiz2=0, exam=0),
        dict(att=0, lab=-1, quiz1=0, quiz2=0, exam=0),
        dict(att=0, lab=0, quiz1=-1, quiz2=0, exam=0),
        dict(att=0, lab=0, quiz1=11, quiz2=0, exam=0),
        dict(att=0, lab=0, quiz1=0, quiz2=-1, exam=0),
        dict(att=0, lab=0, quiz1=0, quiz2=11, exam=0),
        dict(att=0, lab=0, quiz1=0, quiz2=0, exam=-1),
        dict(att=0, lab=0, quiz1=0, quiz2=0, exam=31),
    ],
)
def test_total_score_out_of_range_raises(kwargs):
    with pytest.raises(ValueError):
        calc.total_score(**kwargs)


@pytest.mark.xfail(strict=True, reason="КОД спекийг зөрчсөн: lab 0-40 байх ёстой, код 0-50 зөвшөөрдөг (lab=41 ValueError өгөхгүй)")
def test_total_score_lab_above_40_raises():
    with pytest.raises(ValueError):
        calc.total_score(0, 41, 0, 0, 0)


# --- Давталт 2: нэмэлт тест ---
def test_gpa_all_grades_average():
    assert calc.gpa([100, 100, 0, 0]) == pytest.approx(2.0)


def test_gpa_float_scores_at_boundaries():
    assert calc.gpa([89.99, 90.0]) == pytest.approx(3.5)


def test_scholarship_violation_overrides_top_tier():
    assert calc.scholarship(4.0, 30, True) == 0


def test_scholarship_credits_zero_high_gpa():
    assert calc.scholarship(4.0, 0, False) == 50


def test_total_score_max_valid_is_100():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


def test_total_score_lab_upper_boundary_valid():
    assert calc.total_score(0, 40, 0, 0, 0) == 40
