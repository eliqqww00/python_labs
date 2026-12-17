# Лабораторная работа №10

## Структуры данных: стек, очередь и связный список

### 1. Теоретическая часть

В лабораторной работе рассматриваются основные структуры данных: стек, очередь и односвязный список.

**Стек (Stack)** — структура данных, работающая по принципу LIFO (Last In, First Out): последним добавленный элемент извлекается первым.

**Очередь (Queue)** — структура данных, работающая по принципу FIFO (First In, First Out): первым извлекается элемент, который был добавлен раньше остальных.

**Односвязный список (Linked List)** — структура данных, состоящая из узлов. Каждый узел хранит значение и ссылку на следующий узел.


### Сводная таблица сложностей

| Операция | Сложность |
|---|---|
| Стек: `push`, `pop`, `peek` | `O(1)` |
| Очередь на `deque`: `enqueue`, `dequeue`, `peek` | `O(1)` |
| Очередь на `list`: `pop(0)` | `O(n)` |
| Список: `ll_prepend` | `O(1)` |
| Список: `ll_append`, `ll_insert`, `ll_remove`, достать по индексу, `ll_length` | `O(n)` |
| Список: `ll_reverse`, `ll_to_list`, `ll_from_list`, `ll_repr` | `O(n)` |
| `list.insert(0, x)` | `O(n)` |

### 2. Задание A. Стек и очередь

Для реализации стека используется встроенный тип `list`, а для очереди — `deque` из модуля `collections`.

Реализованы следующие функции:

- `stack_push` — добавление элемента в стек.
```python
def stack_push(st, item):
    """Добавляет элемент на вершину стека.

    st = []; stack_push(st, 1); stack_push(st, 2)  ->  st == [1, 2]
    """
    st.append(item)
```

- `stack_pop` — извлечение верхнего элемента стека.
```python
def stack_pop(st):
    """Удаляет и возвращает верхний элемент стека.
    Если стек пуст, вызывает IndexError.

    stack_pop([1, 2]) -> 2
    """
    if not st:
        raise IndexError("stack is empty: nothing to pop")
    return st.pop()
```
- `stack_peek` — просмотр верхнего элемента без его удаления.
```python
def stack_peek(st):
    """Возвращает верхний элемент стека без удаления.
    Если стек пуст, возвращает None.

    stack_peek([1, 2]) -> 2
    stack_peek([]) -> None
    """
    if not st:
        return None
    return st[-1]
```
- `stack_is_empty` — проверка стека на пустоту.
```python
def stack_is_empty(st):
    """Проверяет, пуст ли стек."""
    return len(st) == 0
```
- `queue_enqueue` — добавление элемента в очередь.
```python
def queue_enqueue(q, item):
    """Добавляет элемент в конец очереди.

    q = deque(); queue_enqueue(q, 1); queue_enqueue(q, 2)  ->  q == deque([1, 2])
    """
    q.append(item)
```
- `queue_dequeue` — извлечение первого элемента очереди.
```python
def queue_dequeue(q):
    """Удаляет и возвращает первый элемент очереди.
    Если очередь пуста, вызывает IndexError.

    queue_dequeue(deque([1, 2])) -> 1
    """
    if len(q) == 0:
        raise IndexError("queue is empty: cannot dequeue")
    return q.popleft()
```
- `queue_peek` — просмотр первого элемента без его удаления.
```python
def queue_peek(q):
    """Возвращает первый элемент очереди без удаления.
    Если очередь пуста, возвращает None.

    queue_peek(deque([1, 2])) -> 1
    queue_peek(deque()) -> None
    """
    if not q:
        return None
    return q[0]
```
- `queue_is_empty` — проверка очереди на пустоту.
```python
def queue_is_empty(q):
    """Проверяет, пуста ли очередь."""
    return len(q) == 0
```

Также реализована функция `is_balanced`, которая проверяет правильность расстановки скобок в строке. Для этого используется стек: открывающие скобки добавляются в него, а закрывающие сравниваются с последней открывающей скобкой.
```python
def is_balanced(s):
    """Проверяет правильность расстановки скобок (), [], {}.
    Остальные символы игнорируются. Используется один проход со стеком.

    is_balanced("([]{})") -> True
    is_balanced("([)]") -> False
    is_balanced("((") -> False
    is_balanced("") -> True
    """
    pairs = {")": "(", "]": "[", "}": "{"}  # закрывающая скобка -> соответствующая открывающая
    st = []
    for ch in s:
        if ch in "([{":
            stack_push(st, ch)
        elif ch in pairs:
            # Для закрывающей скобки соответствующая открывающая должна находиться на вершине стека
            if stack_is_empty(st) or stack_pop(st) != pairs[ch]:
                return False
    return stack_is_empty(st)  # Если в стеке остались элементы, значит, есть незакрытые скобки
```

#### Примеры работы
![](../../images/lab10/structures.png)

### 3. Задание B. Односвязный список

Для реализации односвязного списка создан класс `Node`, который хранит значение узла и ссылку на следующий узел.

Реализованы следующие функции:

- `ll_from_list` — создание связного списка из обычного списка.
```python
def ll_from_list(values):
    """Создаёт связный список из обычного списка.

    ll_from_list([1, 2, 3]) -> [1] -> [2] -> [3] -> None
    ll_from_list([]) -> None
    """
    head = None
    for value in reversed(values):  # Идём с конца: новый узел ссылается на уже созданный список
        head = Node(value, head)
    return head
```
- `ll_to_list` — преобразование связного списка в обычный список.
```python
def ll_to_list(head):
    """Преобразует связный список в обычный список значений.

    ll_to_list(ll_from_list([1, 2, 3])) -> [1, 2, 3]
    """
    result = []
    cur = head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result
```
- `ll_length` — подсчёт количества элементов.
```python
def ll_length(head):
    """Возвращает количество узлов в списке. Один проход от начала, O(n)."""
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count
```
- `ll_prepend` — добавление элемента в начало списка.
```python
def ll_prepend(head, value):
    """Добавляет элемент в начало списка за O(1). Возвращает новую ссылку на начало списка.

    head = ll_prepend(head, 0)
    """
    return Node(value, head)
```
- `ll_append` — добавление элемента в конец списка.
```python
def ll_append(head, value):
    """Добавляет элемент в конец списка за O(n).
    Возвращает ссылку на начало списка (для пустого списка создаёт новую).
    """
    new_node = Node(value)
    if head is None:
        return new_node
    cur = head
    while cur.next is not None:  # Останавливаемся на последнем узле
        cur = cur.next
    cur.next = new_node
    return head
```
- `ll_insert` — вставка элемента по указанному индексу.
```python
def ll_insert(head, idx, value):
    """Вставляет элемент на позицию idx. Возвращает ссылку на начало списка.

    Допустимый диапазон: 0 <= idx <= длина списка.
    В противном случае вызывает IndexError.
    """
    if idx < 0 or idx > ll_length(head):
        raise IndexError(f"index {idx} out of range [0, {ll_length(head)}]")
    if idx == 0:
        return Node(value, head)
    cur = head
    for _ in range(idx - 1):  # Переходим к узлу перед нужной позицией
        cur = cur.next
    cur.next = Node(value, cur.next)  # Новый узел ссылается на прежний следующий узел
    return head
```
- `ll_remove` — удаление элемента по индексу.
```python
def ll_remove(head, value):
    """Удаляет первое вхождение указанного значения. Возвращает ссылку на начало списка.

    Если значение отсутствует в списке, вызывает ValueError.
    """
    if head is None:
        raise ValueError(f"value {value} not found: the list is empty")
    if head.value == value:  # Удаляем первый узел: новым началом становится второй узел
        return head.next
    prev = head
    while prev.next is not None:
        if prev.next.value == value:
            prev.next = prev.next.next  # Пропускаем удаляемый узел
            return head
        prev = prev.next
    raise ValueError(f"value {value} not found")
```
- `ll_reverse` — разворот связного списка.
```python
def ll_reverse(head):
    """Разворачивает список, используя три ссылки: prev, cur и nxt.
    Возвращает ссылку на новый первый узел.
    """
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next   # Сохраняем ссылку на следующий узел
        cur.next = prev  # Меняем направление ссылки на противоположное
        prev = cur       # Перемещаемся вперёд
        cur = nxt
    return prev
```
- `ll_repr` — представление связного списка в виде строки.
```python
def ll_repr(head):
    """Возвращает строковое представление списка в формате [1] -> [2] -> [3] -> None.
    Для пустого списка возвращает None.
    """
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)
```

В отличие от обычного списка Python, элементы связного списка не хранятся последовательно в памяти. Каждый узел содержит ссылку на следующий, поэтому для доступа к элементу по индексу необходимо пройти по списку от начала.

### 4. Задание C. Сравнение производительности структур данных

Для сравнения производительности используются обычный список `list`, очередь `deque` и односвязный список.

- `import timeit` — модуль для измерения времени выполнения операций.
- `from collections import deque` — импорт структуры данных `deque`, используемой для реализации очереди и сравнения скорости удаления элементов.
- `from src.lab04.io_txt_csv import write_csv` — импорт функции для записи результатов измерений в CSV-файл.
- `from src.lab10.linked_list import ll_prepend` — импорт функции для добавления нового узла в начало односвязного списка.

Размеры тестируемых наборов данных задаются в `SIZES = (10_000, 100_000)`. Константа `REPEAT = 3` определяет количество повторений измерения. Из полученных результатов выбирается лучшее время.


```python
import timeit
from collections import deque

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend

SIZES = (10_000, 100_000)
REPEAT = 3  # Количество повторений измерения; выбирается лучшее время
```

#### Функция ```measure(make_data, action)```
Измеряет время выполнения операции с помощью `timeit.timeit()`. Принимает функцию создания данных `make_data` и функцию выполнения операции `action`. Данные подготавливаются до начала измерения. После трёх запусков возвращается минимальное время выполнения.

```python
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
```

#### Функция ```list_pop_all(lst)```

Удаляет все элементы из начала обычного списка с помощью `lst.pop(0)`. При каждом удалении остальные элементы сдвигаются.
```python
def list_pop_all(lst):
    """Удаляет все элементы из начала обычного списка:
    выполняет lst.pop(0) n раз.
    """
    for _ in range(len(lst)):
        lst.pop(0)
```

#### Функция ```deque_pop_all(dq)```

Удаляет все элементы из начала очереди `deque` с помощью `dq.popleft()`. В отличие от обычного списка, сдвиг остальных элементов не требуется.
```python
def deque_pop_all(dq):
    """Удаляет все элементы из начала deque:
    выполняет dq.popleft() n раз.
    """
    for _ in range(len(dq)):
        dq.popleft()
```

#### Функция ```list_insert_front(n)```

Добавляет `n` элементов в начало обычного списка с помощью `lst.insert(0, i)`.
```python
def list_insert_front(n):
    """Добавляет n элементов в начало обычного списка:
    выполняет lst.insert(0, x) n раз.
    """
    lst = []
    for i in range(n):
        lst.insert(0, i)
```

#### Функция ```ll_prepend_n(n)```

Добавляет `n` элементов в начало односвязного списка с помощью `ll_prepend()`. После каждого добавления обновляется ссылка на начало списка `head`.
```python
def ll_prepend_n(n):
    """Добавляет n элементов в начало связного списка:
    выполняет head = ll_prepend(head, x) n раз.
    """
    head = None
    for i in range(n):
        head = ll_prepend(head, i)  # На каждом шаге ссылка на начало списка изменяется
```

#### Функция ```bench_queue(n)```

Сравнивает время удаления всех элементов из `list` и `deque`. Для измерений использует функцию `measure()`. Возвращает название операции, количество элементов и полученные результаты.
```python
def bench_queue(n):
    """Сравнивает время n операций list.pop(0) и deque.popleft()."""
    t_list = measure(lambda: list(range(n)), list_pop_all)
    t_deque = measure(lambda: deque(range(n)), deque_pop_all)
    return ("queue_pop", n, t_list, t_deque)
```

#### Функция ```bench_insert_front(n)```

Сравнивает время добавления элементов в начало обычного и односвязного списков. Также использует `measure()` и возвращает результаты измерений.
```python
def bench_insert_front(n):
    """Сравнивает время n операций list.insert(0, x) и head = ll_prepend(head, x)."""
    t_list = measure(lambda: n, list_insert_front)
    t_ll = measure(lambda: n, ll_prepend_n)
    return ("insert_front", n, t_list, t_ll)
```

#### Функция ```main()```

Основная функция программы. Последовательно запускает оба теста для каждого размера данных из `SIZES`, собирает результаты и выводит их в консоль в виде таблицы.

Для каждой операции рассчитывается коэффициент ускорения: `ratio = t_list / t_other`

Затем результаты сохраняются в CSV-файл `data/lab10/bench.csv` с помощью функции `write_csv()`.

```python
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
```

#### Запуск программы

Для запуска измерений из корневой директории проекта используется команда:
```python -m src.lab10.bench```

### 5. Результаты измерений

По результатам измерений видно, что использование `deque` для извлечения элементов из начала очереди значительно эффективнее обычного списка. Это связано с тем, что операция `pop(0)` требует сдвига остальных элементов.

![](../../images/lab10/bench_file.png)

При добавлении элементов в начало связный список также показывает преимущество, поскольку для добавления нового узла в начало достаточно изменить несколько ссылок.

### 6. Вывод

В ходе лабораторной работы были изучены и реализованы стек, очередь и односвязный список. Были рассмотрены основные операции над этими структурами данных и их особенности.

Также было проведено сравнение производительности обычного списка, `deque` и связного списка. Эксперименты показали, что выбор структуры данных влияет на эффективность программы: для разных операций лучше подходят разные способы хранения и обработки элементов.