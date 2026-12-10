"""Hypothesis шинж чанарууд — calc.py-гийн спецификацаас (толгойн тайлбар) гаргав."""
import pytest
from hypothesis import example, given, strategies as st
import calc

GRADES = {"A", "B", "C", "D", "F"}
ORDER = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}

# Спекийн хүчинтэй муж
ATT = (0, 10)
LAB = (0, 40)
QUIZ = (0, 10)
EXAM = (0, 30)

valid = lambda lo, hi: st.integers(min_value=lo, max_value=hi)


# 1. МУЖ / ИНВАРИАНТ: letter_grade-ийн гаралт үргэлж {A..F}
@given(score=st.floats(min_value=0, max_value=100, allow_nan=False))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADES


# 2. МОНОТОН: оноо өсөхөд үсгэн дүн буурахгүй
@given(
    a=st.floats(min_value=0, max_value=100, allow_nan=False),
    b=st.floats(min_value=0, max_value=100, allow_nan=False),
)
def test_letter_grade_monotonic(a, b):
    lo, hi = min(a, b), max(a, b)
    assert ORDER[calc.letter_grade(lo)] <= ORDER[calc.letter_grade(hi)]


# 3. АЛДААНЫ ГЭРЭЭ: letter_grade мужаас гадуур бол ValueError
@given(
    score=st.one_of(
        st.floats(max_value=-0.001, allow_nan=False, allow_infinity=False),
        st.floats(min_value=100.001, allow_nan=False, allow_infinity=False),
    )
)
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 4. МУЖ: gpa үргэлж 0..4
@given(scores=st.lists(st.floats(min_value=0, max_value=100, allow_nan=False), min_size=1))
def test_gpa_between_0_and_4(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 5. МЕТАМОРФ: дүнгийн дарааллыг сольж голч хэвээр (permutation invariance)
@given(
    scores=st.lists(st.floats(min_value=0, max_value=100, allow_nan=False), min_size=1),
    data=st.data(),
)
def test_gpa_permutation_invariant(scores, data):
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(scores) == pytest.approx(calc.gpa(shuffled))


# 6. ОЛОНЛОГ: scholarship зөвхөн {0, 50, 70, 100}
@given(
    g=st.floats(min_value=0, max_value=4, allow_nan=False),
    c=st.integers(min_value=0, max_value=30),
    v=st.booleans(),
)
def test_scholarship_output_set(g, c, v):
    assert calc.scholarship(g, c, v) in {0, 50, 70, 100}


# 7. ХАМААРАЛ: зөрчилтэй бол үргэлж 0
@given(
    g=st.floats(min_value=0, max_value=4, allow_nan=False),
    c=st.integers(min_value=0, max_value=30),
)
def test_scholarship_violation_zero(g, c):
    assert calc.scholarship(g, c, True) == 0


# 8. МОНОТОН: gpa өсөхөд тэтгэлэг буурахгүй (credits, зөрчил тогтмол)
@given(
    g1=st.floats(min_value=0, max_value=4, allow_nan=False),
    g2=st.floats(min_value=0, max_value=4, allow_nan=False),
    c=st.integers(min_value=0, max_value=30),
)
def test_scholarship_monotonic_in_gpa(g1, g2, c):
    lo, hi = min(g1, g2), max(g1, g2)
    assert calc.scholarship(lo, c, False) <= calc.scholarship(hi, c, False)


# 9. АЛДААНЫ ГЭРЭЭ total_score: НЭГ талбар мужаас гадуур, бусад нь мужид.
#    Талбар бүрийг доод БА дээд талаас нь шалгана.
FIELDS = ["att", "lab", "quiz1", "quiz2", "exam"]
RANGES = {"att": ATT, "lab": LAB, "quiz1": QUIZ, "quiz2": QUIZ, "exam": EXAM}


@st.composite
def one_field_out_of_range(draw):
    bad = draw(st.sampled_from(FIELDS))
    lo, hi = RANGES[bad]
    args = {f: draw(valid(*RANGES[f])) for f in FIELDS}
    args[bad] = draw(
        st.one_of(
            st.integers(min_value=lo - 20, max_value=lo - 1),   # доод тал
            st.integers(min_value=hi + 1, max_value=hi + 20),   # дээд тал
        )
    )
    return args


@pytest.mark.xfail(
    strict=True,
    reason="Нуугдсан алдаа: calc.py лаб-ыг 0..50 хүртэл зөвшөөрдөг (спек 0..40) -> lab=41 ValueError өгөхгүй",
)
@example(args={"att": 0, "lab": 41, "quiz1": 0, "quiz2": 0, "exam": 0})
@given(args=one_field_out_of_range())
def test_total_score_invalid_field_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(**args)


# 10. МУЖ: хүчинтэй оролтод total_score үргэлж 0..100
@given(
    att=valid(*ATT), lab=valid(*LAB), quiz1=valid(*QUIZ),
    quiz2=valid(*QUIZ), exam=valid(*EXAM),
)
def test_total_score_in_0_100(att, lab, quiz1, quiz2, exam):
    assert 0 <= calc.total_score(att, lab, quiz1, quiz2, exam) <= 100
