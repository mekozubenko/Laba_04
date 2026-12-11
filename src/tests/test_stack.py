import pytest

from algorithms.stack import Stack


def test_empty_stack():
    stack = Stack()

    assert len(stack) == 0
    assert bool(stack) is False


def test_push():
    stack = Stack()
    stack.push(1)

    assert len(stack) == 1
    assert stack.peek() == 1


def test_pop():
    stack = Stack()
    stack.push(1)
    stack.push(2)

    assert stack.pop() == 2
    assert len(stack) == 1
    assert stack.peek() == 1


def test_peek():
    stack = Stack()
    stack.push(1)
    stack.push(2)

    assert stack.peek() == 2
    assert stack.peek() == 2
    assert len(stack) == 2


def test_lifo():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)

    assert stack.pop() == 3
    assert stack.pop() == 2
    assert stack.pop() == 1
    assert len(stack) == 0


def test_len():
    stack = Stack()

    assert len(stack) == 0

    stack.push(1)
    stack.push(2)
    assert len(stack) == 2

    stack.pop()
    assert len(stack) == 1


def test_bool():
    stack = Stack()

    assert bool(stack) is False

    stack.push(0)
    assert bool(stack) is True

    stack.pop()
    assert bool(stack) is False


def test_pop_empty():
    stack = Stack()

    with pytest.raises(IndexError):
        stack.pop()


def test_peek_empty():
    stack = Stack()

    with pytest.raises(IndexError):
        stack.peek()


def test_independent_stacks():
    stack1 = Stack()
    stack2 = Stack()

    stack1.push(1)
    stack2.push(2)

    assert stack1.peek() == 1
    assert stack2.peek() == 2

    stack1.pop()

    assert len(stack1) == 0
    assert len(stack2) == 1