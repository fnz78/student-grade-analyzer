"""Run with: python test_grade_analyzer.py"""
from grade_analyzer import (SUBJECTS, analyze_student, class_summary,
                            get_grade, get_status, is_valid_mark,
                            MAX_STUDENTS, parse_count, parse_mark, show)


def same(value):
    return {subject: value for subject in SUBJECTS}


# Grade boundaries
for mark, grade in [(100, "A+"), (90, "A+"), (89.99, "A"), (80, "A"), (79.99, "B"),
                    (70, "B"), (60, "C"), (50, "D"), (40, "E"), (39.99, "F"), (0, "F")]:
    assert get_grade(same(mark)) == grade, (mark, grade)

# Pass/fail: one weak subject fails the student even with a high average
weak = dict(zip(SUBJECTS, [100, 100, 39, 100, 100]))
assert get_status(weak) == "FAIL" and get_grade(weak) == "F"

# Totals
result = analyze_student("1", "Test", dict(zip(SUBJECTS, [50, 60, 70, 80, 90])))
assert (result["total"], result["average"], result["percentage"]) == (350, 70, 70)

# Invalid marks
for bad in [-1, 100.01, float("nan"), float("inf")]:
    assert not is_valid_mark(bad)

# Class summary, including empty class and tied toppers
assert class_summary([]) is None
group = [analyze_student("1", "A", same(90)), analyze_student("2", "B", same(90)),
         analyze_student("3", "C", same(20))]
summary = class_summary(group)
assert summary["toppers"] == ["A", "B"]
assert (summary["passed"], summary["failed"], summary["pass_rate"]) == (2, 1, 66.67)

# Mark input: accepted and rejected text
for text, value in [("0", 0), ("100", 100), ("75", 75), ("75.5", 75.5), (" 40 ", 40)]:
    assert parse_mark(text) == value, text
for text in ["-5", "120", "abc", "", "   ", "@#$", "nan", "inf", "1e2", "1_0", "39.999"]:
    assert parse_mark(text) is None, text

# Student count input
assert parse_count("1", MAX_STUDENTS) == 1 and parse_count("5", MAX_STUDENTS) == 5
for text in ["0", "-2", "2.5", "abc", "", "1000000"]:
    assert parse_count(text, MAX_STUDENTS) is None, text

# Bad data must raise an error, never give a result
for bad in [{}, {"Maths": -1}, {"Maths": 101}, {"Maths": "90"}, {"Maths": None}]:
    for function in (get_grade, get_status):
        try:
            function(bad)
        except ValueError:
            continue
        raise AssertionError(bad)

# Just below a boundary must not be rounded up
near = dict(zip(SUBJECTS, [90, 90, 90, 90, 89.99]))
assert get_grade(near) == "A" and show(89.998) == "89.99"

# All pass, all fail, one student, all tied
assert class_summary([analyze_student("1", "A", same(50))])["failed"] == 0
assert class_summary([analyze_student("1", "A", same(0))])["passed"] == 0
tied = class_summary([analyze_student(str(i), f"S{i}", same(75.5)) for i in range(3)])
assert tied["toppers"] == ["S0", "S1", "S2"] and tied["class_average"] == 75.5

print("All tests passed.")
