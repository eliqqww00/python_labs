import csv
from pathlib import Path
from src.lab08.models import student_fields, student_from_dict, student_to_dict, validate_student
from src.lab04.io_txt_csv import ensure_parent_dir

header = student_fields

# --- служебные функции ---
def ensure_storage(path):
    """Проверить наличие хранилища и создать его при необходимости."""
    path = Path(path)
    if not path.exists():
        save_students(path, [])

def load_students(path) -> list[dict]:
    """Загрузить данные студентов из CSV-файла.

    Args:
        path: Путь к файлу.

    Проверяет наличие заголовка, соответствие колонок и корректность
    записей. Возвращает список студентов в виде словарей.
    """
    ensure_storage(path)
    students=[]

    with Path(path).open('r',newline='',encoding='utf-8') as f:
        reader = csv.DictReader(f)

        if reader.fieldnames is None:
            raise ValueError('в CSV нет строки-заголовка')
        if set(reader.fieldnames) != set(header):
            raise ValueError(f"неверный заголовок CSV: {reader.fieldnames}, ожидается {header}")
        
        for i,row in enumerate(reader,start=2):
            if None in row:
                raise ValueError(f"строка {i}: лишние колонки")
            if None in row.values():
                raise ValueError(f"строка {i}: не хватает колонок")

            try:
                students.append(student_from_dict(row))
            except ValueError as e:
                raise ValueError(f"строка {i}: {e}") from e
    return students

def save_students(path,students):
    """Сохранить список студентов в CSV-файл.

    Args:
        path: Путь к файлу, students: список студентов.

    Полностью перезаписывает файл, записывая заголовок
    и все переданные записи.
    """
    path=Path(path)
    ensure_parent_dir(path)

    with path.open('w',newline='',encoding='utf-8') as f:
        writer = csv.DictWriter(f,fieldnames=header)
        writer.writeheader()
        writer.writerows(students)


# --- CRUD ---
def add_student(path, student:dict) -> None:
    """Добавляет студента в конец файла.

    Сначала проверяет запись через validate_student, затем выполняет
    схему «загрузить -> добавить -> сохранить».

    Бросает ValueError, если запись невалидна или студент с таким fio
    уже есть в хранилище.
    """
    validate_student(student)
    students = load_students(path)
    if any(s['fio'] == student['fio'] for s in students):
        raise ValueError(f"студент {student['fio']} уже существует")
    students.append(student_to_dict(student))
    save_students(path, students)

def list_students(path, sort_by=None) -> list[dict]:
    """Возвращает список всех студентов.

    Args:
        path: Путь к файлу, sort_by: поле сортировки.

    Бросает ValueError, если sort_by имеет другое значение.
    """
    students = load_students(path)
    if sort_by is None:
        return students
    if sort_by not in ('fio','gpa'):
        raise ValueError(f"неизвестное поле сортировки: {sort_by} (допустимо: fio, gpa)")
    return sorted(students, key=lambda s: s[sort_by])

def find_students(path, substr: str) -> list[dict]:
    """Ищет студентов по подстроке в ФИО без учёта регистра.

    Args:
        path: Путь к файлу, substr: строка поиска.

    Поиск выполняется без учёта регистра.
    """
    needle = substr.casefold()
    return [s for s in load_students(path) if needle in s['fio'].casefold()]

def remove_student(path, fio:str) -> int:
    """Удалить записи студента по ФИО.

    Args:
        path: Путь к файлу, fio: ФИО студента.

    Возвращает количество удалённых записей.
    """
    students = load_students(path)
    kept = [s for s in students if s['fio']!=fio]
    removed = len(students) - len(kept)
    if removed:
        save_students(path,kept)
    return removed

def update_student(path, fio: str, **fields) -> bool:
    """Обновить данные существующего студента.

    Args:
        path: Путь к файлу, fio: ФИО студента, **fields: новые значения полей.

    Возвращает True при успешном обновлении и False, если студент не найден.
    """
    for key in fields:
        if key not in header:
            raise KeyError(f'неизвестное поле: {key}')

    students = load_students(path)
    for i,s in enumerate(students):
        if s['fio'] == fio:
            new = student_from_dict({**s, **fields})
            if new['fio'] != fio and any(o['fio'] == new['fio'] for o in students):
                raise ValueError(f"студент {new['fio']} уже существует")
            students[i] = new
            save_students(path, students)
            return True
    return False