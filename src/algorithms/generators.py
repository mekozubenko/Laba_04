import random

def validate(n):
    if type(n) is not int:
        raise TypeError('n должно быть целым неотрицательным числом.')

    if n < 0:
        raise ValueError("n должно быть неотрицательным.")

def generate_random(n, seed=None):
    result = []
    rng = random.Random(seed)
    validate(n)
    for i in range(n):
        result.append(rng.randint(0, n - 1))

    return result

def generate_sorted(n, seed=None):
    result = generate_random(n, seed)
    return sorted(result)

def generate_reversed(n, seed=None):
    result = generate_sorted(n, seed)
    return result[::-1]

def generate_nearly_sorted(n, seed=None):
    result = generate_sorted(n, seed)
    if n < 2:
        return result
    swaps_count = max(1, n // 20)
    rng = random.Random(seed)
    for _ in range(swaps_count):
        i, j = rng.sample(range(n), 2)
        result[i], result[j] = result[j], result[i]

    return result


def generate_duplicates(n, seed=None):
    result = []
    rng = random.Random(seed)
    validate(n)
    for _ in range(n):
        result.append(rng.randint(0, 5))

    return result