import timeit
from collections import deque

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend

SIZES = (10_000, 100_000)
REPEAT = 3  # Количество повторений измерения; выбирается лучшее время

def measure(make_data, action):
    """Измеряет время выполнения action(data) в секундах.
    Данные подготавливаются до начала измерения.
    Из REPEAT запусков выбирается лучшее время.
    """
    best = None
    for _ in range(REPEAT):
        data = make_data()
        t = timeit.timeit(lambda: action(data), number=1)
        if best is None or t < best:
            best = t
    return best

def list_pop_all(lst):
    """Удаляет все элементы из начала обычного списка:
    выполняет lst.pop(0) n раз.
    """
    for _ in range(len(lst)):
        lst.pop(0)

def deque_pop_all(dq):
    """Удаляет все элементы из начала deque:
    выполняет dq.popleft() n раз.
    """
    for _ in range(len(dq)):
        dq.popleft()

def list_insert_front(n):
    """Добавляет n элементов в начало обычного списка:
    выполняет lst.insert(0, x) n раз.
    """
    lst = []
    for i in range(n):
        lst.insert(0, i)

def ll_prepend_n(n):
    """Добавляет n элементов в начало связного списка:
    выполняет head = ll_prepend(head, x) n раз.
    """
    head = None
    for i in range(n):
        head = ll_prepend(head, i)  # На каждом шаге ссылка на начало списка изменяется

def bench_queue(n):
    """Сравнивает время n операций list.pop(0) и deque.popleft()."""
    t_list = measure(lambda: list(range(n)), list_pop_all)
    t_deque = measure(lambda: deque(range(n)), deque_pop_all)
    return ("queue_pop", n, t_list, t_deque)

def bench_insert_front(n):
    """Сравнивает время n операций list.insert(0, x) и head = ll_prepend(head, x)."""
    t_list = measure(lambda: n, list_insert_front)
    t_ll = measure(lambda: n, ll_prepend_n)
    return ("insert_front", n, t_list, t_ll)

def main():
    rows = []
    for n in SIZES:
        rows.append(bench_queue(n))
        rows.append(bench_insert_front(n))

    # Вывод таблицы в консоль
    print(f"{'операция':<14}{'n':>9}{'list, с':>12}{'deque/ll, с':>14}{'во сколько раз':>16}")
    print("-" * 65)
    csv_rows = []
    for name, n, t_list, t_other in rows:
        ratio = t_list / t_other
        print(f"{name:<14}{n:>9}{t_list:>12.6f}{t_other:>14.6f}{ratio:>15.1f}x")
        csv_rows.append((name, n, f"{t_list:.6f}", f"{t_other:.6f}", f"{ratio:.1f}"))

    write_csv(csv_rows, "data/lab10/bench.csv",
              header=("operation", "n", "list_seconds", "deque_or_ll_seconds", "ratio"))

if __name__ == "__main__":
    main()