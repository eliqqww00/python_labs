class Node:
    """Узел односвязного списка: содержит значение и ссылку на следующий узел."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


# Список определяется ссылкой на первый узел (head): Node или None (пустой список).
# Функции, которые могут изменить первый узел, возвращают новую ссылку на него.

def ll_from_list(values):
    """Создаёт связный список из обычного списка.

    ll_from_list([1, 2, 3]) -> [1] -> [2] -> [3] -> None
    ll_from_list([]) -> None
    """
    head = None
    for value in reversed(values):  # Идём с конца: новый узел ссылается на уже созданный список
        head = Node(value, head)
    return head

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

def ll_length(head):
    """Возвращает количество узлов в списке. Один проход от начала, O(n)."""
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count

def ll_prepend(head, value):
    """Добавляет элемент в начало списка за O(1). Возвращает новую ссылку на начало списка.

    head = ll_prepend(head, 0)
    """
    return Node(value, head)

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


if __name__ == "__main__":
    print("linked list")
    head = ll_from_list([1, 2, 3])
    print("from_list:", ll_repr(head))
    print("to_list:", ll_to_list(head), "length:", ll_length(head))
    head = ll_prepend(head, 0)
    print("prepend 0:", ll_repr(head))
    head = ll_append(head, 4)
    print("append 4: ", ll_repr(head))
    head = ll_insert(head, 2, 99)
    print("insert(2, 99):", ll_repr(head))
    head = ll_remove(head, 99)
    print("remove 99:", ll_repr(head))
    head = ll_remove(head, 0)
    print("remove 0 (head):", ll_repr(head))
    try:
        ll_remove(head, 100)
    except ValueError as e:
        print("ValueError:", e)
    try:
        ll_insert(head, 10, 5)
    except IndexError as e:
        print("IndexError:", e)
    print("empty list:", ll_repr(None), "|", ll_repr(ll_from_list([])))

    print("ll_reverse")
    head = ll_from_list([1, 2, 3, 4])
    print("before:   ", ll_repr(head))
    head = ll_reverse(head)
    print("after:", ll_repr(head))