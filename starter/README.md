# Lab13 — Автомат тест үүсгэлт, шинж чанарт суурилсан тест ба LLM уралдаан

**Оюутан:** Б. Аззаяа
**Оюутны код:** B242270803

## Орчин

```text
$ python3 --version
Python 3.14.4

$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

* **Шалгасан модуль:** `calc.py` (`letter_grade`, `gpa`, `scholarship`, `total_score`) — өөрчлөгдөөгүй.
* **AI 1:** Claude Sonnet 5.5 (`tests_ai1/`, `prompts/ai1.md`)
* **AI 2:** Gemini 4 (`tests_ai2/`, `prompts/ai2.md`)

---

## Хэсэг A & B — Pynguin ба Hypothesis

### 1. Хэсэг A (`tests_pynguin/`) ажиглалт ба алдааны дүгнэлт

* `tests_pynguin/test_calc.py` нь `calc.py`-ийн функцүүдийн дуудлагыг автоматаар үүсгэж `20 passed` амжилттай ажилласан (`results/pytest-pynguin.txt`, `results/cov-pynguin.json`).
* Үүссэн тестүүд нь одоогийн кодын гүйцэтгэлийн замуудыг дагасан тул `51, 53`-р мөрүүд (`Miss: 2`, `BrPart: 2`) бүрхэгдээгүй үлдсэн.
* **Нуугдсан алдааг олсон уу?** Үгүй — `total_score` доторх `lab > 50` буруу хязгаарын алдааг (`lab=41..50`) `tests_pynguin` илрүүлээгүй. Бүх `total_score` дуудлагад `lab` нь `10`, `0`, `False`, `-1603`, `4160`, `3113.75`, tuple байсан бөгөөд `41`–`50` муж нэг ч удаа орж ирээгүй.
* **Иш татсан тестүүд (`tests_pynguin/test_calc.py`):**
  * `test_0` — `gpa(scores=b"B\x1fS$H\x96\xd7S\xe6\x0fW-")`, санамсаргүй `bytes` оролтоор дуудаад зөвхөн `ValueError` шидэхийг шалгаж байна. Хүний бичсэн `tests_ai2/test_calc.py::test_gpa_valid_and_empty` нь спецификацийн утгыг (`gpa([90, 80, 70, 60, 0]) == 2.0`) шалгадаг, `test_0` нь docstring-ийн утгыг шалгаагүй.
  * `test_2` — `scholarship(gpa_val=1, credits=530, has_violation=complex(640.137389, 233.043))` дуудаад `assert var_0 == 0` гэж шалгаж байна. `has_violation`-д комплекс тоо өгсөн, assertion нь одоогийн гаралтыг тогтоож байгаа бөгөөд `0` нь GPA босгоос ч, зөрчлөөс ч гарч болох тул юуг шалгаж байгаа нь тодорхойгүй. Хүний `test_scholarship_rules` нь `(3.8, 15, False, 100)`, `(3.4, 12, False, 70)`, `(3.2, 10, False, 50)` гэж docstring-ийн дүрэм бүрийг тусгаарлан шалгадаг.
  * `test_4` — `gpa(scores={61.05})` (жагсаалт биш `set`) нь `≈ 1.0` гарахыг шалгаад, `total_score(att=var_45, lab=10, quiz1=-25.63, ...)`-д `ValueError` хүлээж байна. `quiz1=-25.63` нь аль хэдийн хүчингүй тул аль талбар `ValueError` шидснийг ялгахгүй. Хүний `test_total_score_invalid_bounds` нь талбар бүрийг нэг нэгээр нь алдаатай болгож (`att=-1`, `att=11`, `lab=-1`, ..., `exam=31`) тусгаарладаг.
  * `test_19` — `total_score(att=True, lab=0, quiz1=0, quiz2=0, exam=2) == 3` ба `scholarship(gpa_val=3, credits=0, has_violation=None) == 50` гэж шалгаж байна. `bool`-ийг тоо, `None`-ийг «зөрчилгүй» гэж үзсэн одоогийн гаралтыг тогтоосон, спецификацид эдгээр оролт байхгүй.
* **Хүний тестээс гол ялгаа:** Pynguin-ий тестүүд `test_0`, `test_1` гэх мэт утгагүй нэртэй, `bytes`, `complex`, `set`, `lambda` зэрэг спецификацид байхгүй төрлийн оролттой, assertion нь одоогийн гаралтыг (`ValueError`, `== 0`) тогтоодог. Нэг сценарийг утга сольж давтсан тестүүд (`test_12`, `test_13`) байна. Мөн `test_11` дотор модулийн docstring-ийг бүхлээр нь `quiz1`-ийн `dict` түлхүүр болгон оруулсан нь Pynguin эх кодын тэмдэгт мөрийг оролтын тогтмол болгон ашигладаг гэдгийг харуулж байна, спецификацийг «ойлгосон» гэсэн үг биш. Хүний тестүүд нь docstring-ийн дүрмээс гарсан зааг утгуудыг (`59.99`/`60.0`, `lab=41`) шалгадаг.

### 2. Хэсэг B (`tests_hypothesis/`) шинж чанар, сөрөг жишээ ба `xfail`

* Муж/инвариант, монотон чанар, алдааны гэрээ (`ValueError`), метаморф шинж чанар болон олонлогийн шалгалт зэрэг нийт 10 property тест (`4+` төрөл) бичиж, `total_score`-ийн талбар бүрийг доод ба дээд талаас нь өргөн мужаар шалгасан.
* Анхны ажиллуулалтаар `test_total_score_invalid_field_raises` тест `args={'att': 0, 'lab': 41, 'quiz1': 0, 'quiz2': 0, 'exam': 0}` хумигдсан сөрөг жишээгээр унаж (`1 failed, 9 passed`), гаралтыг `results/hypothesis-bug.txt`-д хадгалсан.
* Код буруу тул тестийг устгалгүй `@example(...)` болон `@pytest.mark.xfail(strict=True, ...)`-ээр тогтоосон (`9 passed, 1 xfailed`).

---

## Хэсэг C — Хоёр AI-гийн уралдаан ба засварын бүртгэл

* **Prompt-ууд:** AI-д өгсөн анхны болон давталтын prompt-уудыг бүтнээр нь AI-гийн нэр, загвар, огноотой `prompts/ai1.md` (Claude Sonnet 5.5, 2026-12-10), `prompts/ai2.md` (Gemini 4, Auto горим, Web, 2026-12-10) файлуудад хадгалсан.
* **Анхны улаан гаралт:** `results/ai1-red-initial.txt` (`1 failed, 48 passed`, `--runxfail`-ээр), `results/ai2-red-initial.txt` (`2 failed, 30 passed`, gpa assertion засахаас өмнөх хувилбар).
* **Алдааг барьсан тестийг устгаагүй:** `lab > 40` шалгаж унасан тохиолдлыг код буруу гэж үзэн `@pytest.mark.xfail(strict=True, ...)`-ээр тэмдэглэсэн.

### Засварын хүснэгт

| Тест | Алдааны мөр | Аль нь буруу | Юу хийсэн |
| :--- | :--- | :--- | :--- |
| AI 1 `tests_ai1/test_calc.py::test_total_score_lab_above_40_raises` | `tests_ai1/test_calc.py:86` — `Failed: DID NOT RAISE <class 'ValueError'>` (`results/ai1-red-initial.txt`) | Код буруу | `calc.py` нь `lab`-ийг 0-50 зөвшөөрдөг, спек 0-40. Тестийг устгалгүй `@pytest.mark.xfail(strict=True, ...)` тавьсан |
| AI 2 `tests_ai2/test_calc.py::test_gpa_calculation_and_empty_error` (засварын дараа `test_gpa_valid_and_empty`) | `tests_ai2/test_calc.py:28` — `assert 2.0 == 2.4 ± 2.4e-06` (`results/ai2-red-initial.txt`) | AI буруу (hallucination) | `[90, 80, 70, 60, 0]`-ийн дундаж `2.0` тул хүлээлтийг `pytest.approx(2.0)` болгож зассан |
| AI 2 `tests_ai2/test_calc.py::test_total_score_lab_over_40_raises` | `tests_ai2/test_calc.py:66` — `Failed: DID NOT RAISE <class 'ValueError'>` (`results/ai2-red-initial.txt`) | Код буруу | `@pytest.mark.xfail(strict=True, ...)` тавьсан |

> Тэмдэглэл: `results/ai1-red-initial.txt` нь `/tmp` дахь хуулбар дээр, `results/ai2-red-initial.txt` нь репо дээр ажиллуулсан гаралт. Мөрийн дугаар нь засвараас өмнөх хувилбарынх.

### Давталт: өмнө / дараах харьцуулалт

| | Тестийн тоо | Line | Branch | Давталтаар нэмсэн зүйл |
| :--- | :---: | :---: | :---: | :--- |
| AI 1 (Claude) | 43 → 49  | 39/39 → 39/39 (100%) | 30/30 → 30/30 (100%) | `test_gpa_all_grades_average`, `test_gpa_float_scores_at_boundaries`, `test_scholarship_violation_overrides_top_tier`, `test_scholarship_credits_zero_high_gpa`, `test_total_score_max_valid_is_100`, `test_total_score_lab_upper_boundary_valid` |
| AI 2 (Gemini) | 32 → 33 | 39/39 → 39/39 (100%) | 30/30 → 30/30 (100%) | `letter_grade` дээр ε заагууд (`59.99`/`60.0` ... `89.99`/`90.0`), `scholarship`-ийн `(2.0, 10, False, 0)` кейс |

(`results/cov-ai1-before.json`, `cov-ai1-after.json`, `cov-ai2-before.json`, `cov-ai2-after.json`)

`cov-*-before.json` нь хоёр AI дээр аль хэдийн 100/100 байсан тул давталт coverage-ийг ахиулаагүй. Давталтын нөлөө тестийн чанарт гарсан:

* **AI 1:** шинэ зааг (бутархай оноо, `total_score = 100`), хосолсон нөхцөл (зөрчил × дээд тэтгэлэг, `credits=0` × өндөр GPA) нэмэгдсэн.
* **AI 2:** prompt «нөхцөл бүрийн заагийн утга (x−ε, x, x+ε) ба хосолсон нөхцөл» гэж хүссэн ч үр дүн хязгаарлагдмал: `letter_grade` дээр ε заагууд орсон. `scholarship` (GPA `3.8`, `3.4`, `3.2`; кредит `15`, `12`, `10`) болон `total_score` дээр ε шалгалт ороогүй, хосолсон нөхцөлөөс зөвхөн зөрчил × дээд GPA байна.

---

## Нэгдсэн харьцуулалтын хүснэгт

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
| :--- | :---: | :---: | :--- |
| Pynguin | 94.9% | 93.3% | Үгүй (`lab > 50` зөрүүг илрүүлээгүй) |
| Hypothesis | 84.6% | 80.0% | Тийм (`lab=41` сөрөг жишээгээр олж, `@example` + `xfail(strict=True)`-ээр тогтоосон) |
| AI 1 (Claude) | 100.0% | 100.0% | Тийм (`lab > 40` шалгах тестээр олж, `xfail(strict=True)` тавьсан) |
| AI 2 (Gemini) | 100.0% | 100.0% | Тийм (`lab > 40` шалгах тестээр олж, `xfail(strict=True)` тавьсан) |

---

## Дүгнэлт

Pynguin нь нэгж тестийн суурийг хурдан үүсгэхэд сайн байсан ч оролтууд нь санамсаргүй, assertion нь одоогийн гаралтыг тогтоодог тул `lab > 50` алдааг илрүүлээгүй. Hypothesis нь спецификацийн инвариант болон хязгаарын зөрүүг хумигдсан сөрөг жишээгээр илрүүлэхэд илүү үр дүнтэй байв. AI 1 болон AI 2 нь docstring спецификацид тулгуурлан зааг утга, алдааны зам, `parametrize` тестүүдийг хурдан гаргаж, анхны ажиллуулалтаараа аль хэдийн 100% хамралтад хүрсэн. Давталт нь coverage-ийг ахиулаагүй, харин AI 1 дээр шинэ зааг ба хосолсон нөхцөл, AI 2 дээр `letter_grade`-ийн ε заагуудыг нэмсэн. AI 2 дээр `2.4` гэсэн буруу тооцооллын hallucination гарсныг гараар нягтлан зассан. Хамралт өндөр байх нь алдаа заавал олдоно гэсэн үг биш бөгөөд Лекц 9, 11-д үзсэнчлэн мөр эсвэл салааг ажиллуулах нь зөвхөн гүйцэтгэгдэх чадварыг харуулдаг болохоос үр дүнг шалгах oracle бүрэн эсэхийг баталгаажуулахгүй. Хэрэв хэрэгжүүлэлтийн логик өөрөө спецификациас зөрсөн (`lab > 50`) бол 100% хамралт ч алдааг барихгүй өнгөрөөж болдог. Мөн mutation/property шинжилгээгээр алдаа илрүүлэх хүч нь зөвхөн statement/branch coverage-аас илүү нарийн шалгуур болдог. Бодит төсөлд Pynguin болон LLM-ийг эхний unit тест, регресс тест, хамралтын цоорхойг нөхөхөд хэрэглэнэ. Харин бизнес дүрэм, санхүү/тооцооллын логик, оролтын хязгаарлалт ихтэй модулиудад Hypothesis болон спецификацид суурилсан тестийг заавал хослуулан хэрэглэх нь зүйтэй.