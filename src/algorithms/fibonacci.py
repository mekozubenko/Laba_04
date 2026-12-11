def fibonacci_iterative(n):
    if type(n) is not int:
        raise TypeError('n должно быть числом типа int.')
    if n < 0:
        raise ValueError('Число n должно быть неотрицательным целым числом.')
    a = 0
    b = 1
    for _ in range(n):
        a, b = b, a + b
    return a

def fibonacci_recursive(n):
    if type(n) is not int:
        raise TypeError('n должно быть числом типа int.')
    if n < 0:
        raise ValueError('Число n должно быть неотрицательным целым числом.')
    if n == 0 or n == 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

