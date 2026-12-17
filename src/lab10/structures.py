from collections import deque

# Стек (LIFO)
def stack_push(st, item):
    """Добавляет элемент на вершину стека.

    st = []; stack_push(st, 1); stack_push(st, 2)  ->  st == [1, 2]
    """
    st.append(item)

def stack_pop(st):
    """Удаляет и возвращает верхний элемент стека.
    Если стек пуст, вызывает IndexError.

    stack_pop([1, 2]) -> 2
    """
    if not st:
        raise IndexError("stack is empty: nothing to pop")
    return st.pop()

def stack_peek(st):
    """Возвращает верхний элемент стека без удаления.
    Если стек пуст, возвращает None.

    stack_peek([1, 2]) -> 2
    stack_peek([]) -> None
    """
    if not st:
        return None
    return st[-1]

def stack_is_empty(st):
    """Проверяет, пуст ли стек."""
    return len(st) == 0


# Очередь (FIFO)
def queue_enqueue(q, item):
    """Добавляет элемент в конец очереди.

    q = deque(); queue_enqueue(q, 1); queue_enqueue(q, 2)  ->  q == deque([1, 2])
    """
    q.append(item)

def queue_dequeue(q):
    """Удаляет и возвращает первый элемент очереди.
    Если очередь пуста, вызывает IndexError.

    queue_dequeue(deque([1, 2])) -> 1
    """
    if len(q) == 0:
        raise IndexError("queue is empty: cannot dequeue")
    return q.popleft()

def queue_peek(q):
    """Возвращает первый элемент очереди без удаления.
    Если очередь пуста, возвращает None.

    queue_peek(deque([1, 2])) -> 1
    queue_peek(deque()) -> None
    """
    if not q:
        return None
    return q[0]

def queue_is_empty(q):
    """Проверяет, пуста ли очередь."""
    return len(q) == 0


# Задача на стек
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


if __name__ == "__main__":
    print("stack")
    st = []
    stack_push(st, 1)
    stack_push(st, 2)
    stack_push(st, 3)
    print("stack:", st, "peek:", stack_peek(st))
    print("pop:", stack_pop(st), "->", st)
    print("is_empty", stack_is_empty(st))
    try:
        stack_pop([])
    except IndexError as e:
        print("IndexError:", e)
    print("peek empty:", stack_peek([]))

    print()
    print("queue")
    q = deque()
    queue_enqueue(q, "a")
    queue_enqueue(q, "b")
    queue_enqueue(q, "c")
    print("queue:", list(q), "peek:", queue_peek(q))
    print("dequeue:", queue_dequeue(q), "->", list(q))
    print("is_empty", queue_is_empty(q))

    try:
        queue_dequeue(deque())
    except IndexError as e:
        print("IndexError:", e)
    print("peek empty:", queue_peek(deque()))

    print()
    print("is_balanced")
    for s in ["([]{})", "([)]", "((", "", "a(b[c]d)e", "))(("]:
        print(f"{s} -> {is_balanced(s)}")