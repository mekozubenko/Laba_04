class Stack:
    """
    Стек, реализованный на основе списка по принципу LIFO.
    Методы pop() и peek() вызывают IndexError,
    если стек пуст.
    """
    def __init__(self):
        self._items = list()

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if len(self._items) == 0:
            raise IndexError('Стек пуст.')
        return self._items.pop()

    def peek(self):
        if len(self._items) == 0:
            raise IndexError('Стек пуст.')
        return self._items[-1]

    def __len__(self):
        return len(self._items)

    def __bool__(self):
        return bool(self._items)
