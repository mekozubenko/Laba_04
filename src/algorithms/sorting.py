def insertion_sort(arr, key=None):
    """
    Сортирует список методом вставок.
    Передаваемые параметры:
        arr: исходный список.
        key: функция получения ключа сравнения.
    Возвращает:
        Новый отсортированный список.
        Исходный список не изменяется.
    Исключения:
        TypeError: если входные данные не являются списком
        или сравниваемые значения несовместимы.
    """
    if not isinstance(arr, list):
        raise TypeError("Входные данные должны быть списком.")
    result = arr.copy()
    if key is None:
        key = lambda x: x
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and key(current) < key(result[j]):
            result[j+1] = result[j]
            j -= 1
        result[j+1] = current

    return result

def merge_sort(arr, key=None):
    """
    Сортирует список методом слияния.
    Передаваемые параметры:
        arr: исходный список.
        key: функция получения ключа сравнения.
    Возвращает:
        Новый отсортированный список.
        Исходный список не изменяется.
    Исключения:
        TypeError: если arr не является списком
        или сравниваемые значения несовместимы.
    """
    if not isinstance(arr, list):
        raise TypeError("Входные данные должны быть списком.")
    if len(arr) < 2:
        return arr.copy()
    if key is None:
        key = lambda x: x
    mid = len(arr) // 2
    left = merge_sort(arr[:mid], key)
    right = merge_sort(arr[mid:], key)
    return merge(left, right, key)

def merge(left, right, key):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
