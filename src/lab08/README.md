### Лабораторная работа 8

#### Задание src/lab08/models.py

```python
from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")

def _clean(fio, birthdate, group, gpa):
    """Проверяет значения полей, возвращает их в нормальном виде (строки без пробелов, gpa float)."""
    for name, v in (("fio", fio), ("group", group)):
        if not isinstance(v, str) or not v.strip():
            raise ValueError(f"{name}: ожидалась непустая строка, получено {v!r}")
    try:
        d = date.fromisoformat(birthdate)           
        if d.isoformat() != birthdate:              
            raise ValueError
    except (ValueError, TypeError):
        raise ValueError(f"birthdate: ожидалась дата ГГГГ-ММ-ДД, получено {birthdate!r}")
    if d > date.today():
        raise ValueError(f"birthdate: дата в будущем: {birthdate!r}")
    if type(gpa) not in (int, float) or not 0 <= gpa <= 5:   
        raise ValueError(f"gpa: ожидалось число 0..5, получено {gpa!r}")
    return fio.strip(), birthdate, group.strip(), float(gpa)


def _check_keys(rec):
    """ValueError, если rec — не словарь или набор ключей не равен STUDENT_FIELDS."""
    if not isinstance(rec, dict):
        raise ValueError(f"запись должна быть словарём, получено {rec!r}")
    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError(f"ключи: нет {sorted(set(STUDENT_FIELDS) - set(rec))}, "
                         f"лишние {sorted(set(rec) - set(STUDENT_FIELDS))}")


def make_student(fio, birthdate, group, gpa):
    """Собирает запись Student, проверив каждое поле. ValueError при плохих данных.

    make_student("Иванов Иван", "2007-05-14", "БИВТ-26-6-1", 4)
    -> {'fio': 'Иванов Иван', 'birthdate': '2007-05-14', 'group': 'БИВТ-26-6-1', 'gpa': 4.0}
    """
    fio, birthdate, group, gpa = _clean(fio, birthdate, group, gpa)
    return {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}


def validate_student(rec):
    """Проверяет готовую запись: набор ключей и значения. ValueError при ошибке."""
    _check_keys(rec)
    _clean(rec["fio"], rec["birthdate"], rec["group"], rec["gpa"])


def student_age(rec, today=None):
    """Полных лет на дату today (по умолчанию сегодня).

    student_age({"birthdate": "2007-09-20"}, date(2026, 9, 19)) -> 18
    """
    b = date.fromisoformat(rec["birthdate"])
    today = today or date.today()
    return today.year - b.year - ((today.month, today.day) < (b.month, b.day))


def format_student(rec):
    """Красивый вывод: 'Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30'."""
    parts = rec["fio"].split()
    initials = ""
    for p in parts[1:]:
        initials += p[0] + "."
    return f"{parts[0]} {initials} ({rec['group']}), {student_age(rec)} лет, GPA {rec['gpa']:.2f}"


def student_to_dict(rec):
    """Копия записи (не та же самая!) для сериализации. Исходная не меняется."""
    validate_student(rec)
    return {k: rec[k] for k in STUDENT_FIELDS}


def student_from_dict(d):
    """Десериализация: ровно нужные ключи, gpa -> float, валидация. Возвращает новую запись."""
    _check_keys(d)
    return make_student(d["fio"], d["birthdate"], d["group"], d["gpa"])
```

#### src/lab08/serialize.py

```python
import json

from src.lab08.models import student_from_dict, student_to_dict, format_student

def students_to_json(students, path):
    """Сохраняет список записей в JSON-массив."""
    data = [student_to_dict(s) for s in students]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path):
    """Читает JSON-массив. Политика strict: первая битая запись -> ValueError с номером."""
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    if not isinstance(raw, list):
        raise ValueError("Ожидался список записей")

    result = []
    for i, item in enumerate(raw, start=1):
        try:
            result.append(student_from_dict(item))
        except ValueError as e:
            raise ValueError(f"Запись №{i}: {e}")
    return result


if __name__ == "__main__":
    students = students_from_json("data/lab08/students_input.json")
    for s in students:
        print(format_student(s))
    students_to_json(students, "data/lab08/students_output.json")
    try:
        students_from_json("data/lab08/students_bad.json")
    except ValueError as e:
        print("ValueError:", e)
```

![](../../images/lab08/01.png)
![](../../images/lab08/02.png)