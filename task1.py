def find_min_max(arr):
    # Базовий випадок: один елемент
    if len(arr) == 1:
        return arr[0], arr[0]

    # Базовий випадок: два елементи
    if len(arr) == 2:
        return (min(arr[0], arr[1]), max(arr[0], arr[1]))

    # Рекурсивний поділ
    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    return min(left_min, right_min), max(left_max, right_max)

arr = [3, 5, 1, 8, 2, 4]
result = find_min_max(arr)
print(result)  # (1, 8)