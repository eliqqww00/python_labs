# Отчет по лабораторной работе №9

## Реализация функций CRUD над студентами / модуль `group.py`
Все функции получают путь к CSV-файлу первым аргументом и не хранят состояние внутри себя. Каждая изменяющая операция (add, remove, update) работает по схеме загрузить → изменить в памяти → сохранить файл целиком (), потому что CSV не умеет менять одну строку на месте. Читающие операции (list, find) файл не изменяют.

### Импортируемые библиотеки
* `csv` – стандартная библиотека, DictReader и DictWriter для чтения и записи строк как словарей.
* `pathlib.Path` – стандартная библиотека, работа с путями и создание каталогов.
* `src.lab08.models` – модуль ЛР8: student_fields, student_from_dict, student_to_dict, validate_student.
* `src.lab04.io_txt_csv` - проверяет наличие родительских папок, если их нет, то создает их
```python 
import csv
from pathlib import Path
from src.lab08.models import student_fields, student_from_dict, student_to_dict, validate_student
from src.lab04.io_txt_csv import ensure_parent_dir
```

### Служебные функции хранилища
1. `ensure_storage(path)` - если файла нет, создаёт недостающие каталоги и сам файл с одной строкой-заголовком. Если файл уже есть, ничего не делает и содержимое не трогает.
```python
def ensure_storage(path):
    """Проверить наличие хранилища и создать его при необходимости.

    Args:
        path: Путь к файлу.
    """
    path = Path(path)
    if not path.exists():
        save_students(path, [])
```

2. `load_students(path)` — загружает студентов из CSV-файла, проверяет заголовок, количество колонок и корректность каждой записи. Возвращает список студентов.
```python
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
```

3. `save_students(path, students)` — сохраняет список студентов в CSV-файл. Перед записью создаёт необходимые родительские папки, затем записывает заголовок и данные.
```python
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
```

### CRUD
1. `add_student(path, student)` — добавляет нового студента в хранилище. Проверяет корректность данных и отсутствие студента с таким же ФИО.
```python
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
```

2. `list_students(path, sort_by=None)` — возвращает список всех студентов. При указании sort_by сортирует записи по ФИО или среднему баллу.
```python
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
```

3. `find_students(path, substr)` — ищет студентов по указанной подстроке в ФИО без учёта регистра.
```python
def find_students(path, substr: str) -> list[dict]:
    """Ищет студентов по подстроке в ФИО без учёта регистра.

    Args:
        path: Путь к файлу, substr: строка поиска.

    Поиск выполняется без учёта регистра.
    """
    needle = substr.casefold()
    return [s for s in load_students(path) if needle in s['fio'].casefold()]
```

4. `remove_student(path, fio)` — удаляет из хранилища студента с указанным ФИО и возвращает количество удалённых записей.
```python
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
```

5. `update_student(path, fio, **fields)` — изменяет данные существующего студента. Проверяет названия переданных полей и сохраняет обновлённую запись. Возвращает True, если студент найден и изменён, и False, если студент не найден.
```python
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
```

## CLI / `cli_students.py`
### Импортируемые библиотеки
* `argparse` — обработка аргументов командной строки.
* `sys` — вывод ошибок в stderr и завершение программы.
* `make_student, format_student` — создание и форматирование записей студентов.
* `ensure_storage, add_student, list_students, find_students, remove_student, update_student` — создание CSV-хранилища и выполнение операций добавления, просмотра, поиска, удаления и изменения данных студентов.
```python
import argparse
import sys
from src.lab08.models import make_student, format_student
from src.lab09.group import ensure_storage, add_student, list_students, find_students, remove_student, update_student
```

`default_db` — переменная, хранящая путь к CSV-файлу с данными студентов по умолчанию.
```python
default_db = 'data/lab09/students.csv'
```

`fail(message)` — функция для вывода сообщения об ошибке в поток stderr и завершения программы с кодом 1.
```python
def fail(message):
    """Печатает ошибку в stderr и завершает программу с кодом 1."""
    print(f"Ошибка: {message}", file=sys.stderr)
    raise SystemExit(1)
```

Настройка парсера (`argparse`):
```python
def main():
    #общий параметр db для всех подкоманд
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument('--db', default=default_db, help=f'путь к csv-хранилищу, по умолчанию: {default_db}')

    parser = argparse.ArgumentParser(description="Утилита для хранилища студентов (CSV)")
    sub = parser.add_subparsers(dest="cmd")

    p = sub.add_parser('add', parents=[common], help='добавить студента')
    p.add_argument('--fio', required=True, help='ФИО студента')
    p.add_argument('--birthdate', required=True, help='дата рождения, формат ГГГГ-ММ-ДД')
    p.add_argument('--group', required=True, help='группа')
    p.add_argument('--gpa', type=float, required=True, help='средний балл от 0 до 5')

    p = sub.add_parser('list', parents=[common], help='вывести всех студентов')
    p.add_argument('--sort',choices=['fio','gpa'],help='сортировка по ФИО или среднему баллу')

    p = sub.add_parser('find', parents=[common], help='найти студента')
    p.add_argument('--q', required=True, help='подстрока для поиска (регистр не важен)')

    p = sub.add_parser('remove', parents=[common], help='удалить студента')
    p.add_argument('--fio', required=True, help='ФИО удаляемого студента')

    p = sub.add_parser('update', parents=[common], help='изменить данные студента')
    p.add_argument('--fio', required=True, help='ФИО студента, чьи данные меняем')
    p.add_argument("--gpa", type=float, help="новый средний балл")
    p.add_argument("--group", help="новая группа")
    p.add_argument("--birthdate", help="новая дата рождения, формат ГГГГ-ММ-ДД")

    args = parser.parse_args()
    
    if args.cmd is None:
        parser.error("укажите подкоманду: add, list, find, remove, update")


    try:
        ensure_storage(args.db)

        if args.cmd == "add":
            student = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, student)
            print(f"Добавлен: {format_student(student)}")

        elif args.cmd == "list":
            students = list_students(args.db, args.sort)
            if not students:
                print("Студентов нет")
            for s in students:
                print(format_student(s))

        elif args.cmd == "find":
            students = find_students(args.db, args.q)
            if not students:
                print("Ничего не найдено")
            for s in students:
                print(format_student(s))

        elif args.cmd == "remove":
            print(f"Удалено записей: {remove_student(args.db, args.fio)}")

        elif args.cmd == "update":
            fields = {}
            if args.gpa is not None:
                fields["gpa"] = args.gpa
            if args.group is not None:
                fields["group"] = args.group
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            if not fields:
                parser.error("укажите хотя бы одно поле для изменения: --gpa, --group или --birthdate")
            if update_student(args.db, args.fio, **fields):
                print(f"Обновлено: {args.fio}")
            else:
                fail(f"студент не найден: {args.fio}")
    except KeyError as e:
        fail(e.args[0])
    except (ValueError, FileNotFoundError) as e:
        fail(e)

if __name__ == '__main__':
    main()
```
1. Параметр `--db`. Задаётся в общем парсере common с `add_help=False`, чтобы использовать его во всех подкомандах без дублирования. Подключается к ним через `parents=[common]`. По умолчанию используется путь `data/lab09/students.csv`.

2. Подкоманды. Создаются через `add_subparsers(dest="cmd")`: add, list, find, remove, update. Для add все аргументы обязательные, для update обязателен только `--fio`, остальные поля необязательные. Для `--sort` заданы допустимые значения fio и gpa.

3. Обработка ошибок. Функция `fail()` выводит сообщение об ошибке в stderr и завершает программу с кодом 1. В основном блоке обрабатываются ValueError, KeyError и FileNotFoundError. Ошибки аргументов (например, отсутствие подкоманды или попытка update без указания полей) обрабатываются через `argparse` с кодом возврата 2.

## Работа парсера
### Блок создания файлов и добавления студентов
![](../../images/lab09/add.png)

### Файл после
![](../../images/lab09/file_after_add.png)

### Блок взаимодействия
![](../../images/lab09/interactions_2.jpg)
*сортировка по фио + поиск*

![](../../images/lab09/sort.png)
*вывод без сортировки*

![](../../images/lab09/interactions_1.jpg)
*изменение + удаление студента*

### Что осталось в csv после
![](../../images/lab09/file_after_all.png)

### Блок ошибок
![](../../images/lab09/errors.png)