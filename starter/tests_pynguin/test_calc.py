#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"B\x1fS$H\x96\xd7S\xe6\x0fW-")


def test_1():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-2936.38)


def test_2():
    var_0 = calc_.scholarship(
        gpa_val=1, credits=530, has_violation=complex(640.137389, 233.043)
    )
    assert var_0 == 0


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=False)


def test_4():
    var_45 = calc_.gpa(scores={61.05})
    assert var_45 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_46 = (
        lambda *args, **kwargs: "BFИрц 0-10 хоорондFДүнгүй голч бодох боломжгүйFШалгалт 0-30 хооронд"
    )
    with pytest.raises(ValueError):
        calc_.total_score(att=var_45, lab=10, quiz1=-25.63, quiz2=var_46, exam=var_46)


def test_5():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1707, credits=1294, has_violation=set())


def test_6():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=648.22, credits=False, has_violation={})


def test_7():
    var_0 = calc_.scholarship(gpa_val=True, credits=False, has_violation=())
    assert var_0 == 0
    var_65 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_65 == 0


def test_8():
    var_60 = complex
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=-1603, quiz1=var_60, quiz2=var_60, exam=var_60)


def test_9():
    var_35 = list
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=True, credits=-2438.64, has_violation=var_35)


def test_10():
    with pytest.raises(ValueError):
        calc_.total_score(att=-668.8, lab=4160, quiz1={False}, quiz2={}, exam={})


def test_11():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=61.05,
            lab=("!D35X(}gr{", False),
            quiz1={
                '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': True,
                "Шалгалт 0-30 хооронд": "s~Ohg~n[N8|(?~",
                "Сорил 0-10 хооронд": "[mK,Vw\x0ct>7u ^q",
            },
            quiz2=b"\xc9",
            exam={-1702, -1326, 637},
        )


def test_12():
    var_45 = calc_.gpa(scores={61.05})
    assert var_45 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_50 = (
        lambda *args, **kwargs: "BFИрц 0-10 хоорондFДүнгүй голч бодох боломжгүйFШалгалт 0-30 хооронд"
    )
    var_54 = 258.8242982985313
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_45, lab=False, quiz1=var_45, quiz2=var_54, exam=var_50
        )


def test_13():
    var_45 = calc_.gpa(scores={61.05})
    assert var_45 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_50 = (
        lambda *args, **kwargs: "BFИрц 0-10 хоорондFДүнгүй голч бодох боломжгүйFШалгалт 0-30 хооронд"
    )
    var_54 = -160.7
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_45, lab=False, quiz1=var_45, quiz2=var_54, exam=var_50
        )


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"a\x7f")


def test_15():
    var_0 = calc_.scholarship(gpa_val=True, credits=False, has_violation=())
    assert var_0 == 0


def test_16():
    var_45 = calc_.gpa(scores={61.05})
    assert var_45 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_50 = (
        lambda *args, **kwargs: "BFИрц 0-10 хоорондFДүнгүй голч бодох боломжгүйFШалгалт 0-30 хооронд"
    )
    var_54 = 3113.75
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_45, lab=var_54, quiz1=var_54, quiz2=var_50, exam=tuple
        )


def test_17():
    var_0 = calc_.scholarship(gpa_val=True, credits=False, has_violation=())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=1273.09, quiz2=var_0, exam=False)


def test_18():
    var_0 = calc_.scholarship(gpa_val=True, credits=False, has_violation=())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=-367)


def test_19():
    var_0 = calc_.scholarship(gpa_val=True, credits=False, has_violation=())
    assert var_0 == 0
    var_78 = calc_.scholarship(gpa_val=2, credits=var_0, has_violation=False)
    var_99 = calc_.total_score(att=True, lab=var_0, quiz1=var_0, quiz2=var_78, exam=2)
    assert var_99 == 3
    var_101 = calc_.scholarship(gpa_val=var_99, credits=var_0, has_violation=None)
    assert var_101 == 50
