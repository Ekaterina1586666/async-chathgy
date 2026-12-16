import random
import time
import matplotlib.pyplot as plt


# 01. Бинарный поиск
def binary_search(arr: list, target: int) -> int:
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# Линейный поиск для сравнения
def linear_search(arr: list, target: int) -> int:
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


# 03. Тест на отсортированном списке из 100 случайных чисел
random.seed(42)
sorted_numbers = sorted(random.sample(range(1, 500), 100))
print("Список (первые 15 элементов):", sorted_numbers[:15])

test_targets = [
    sorted_numbers[0],
    sorted_numbers[49],
    sorted_numbers[-1],
    -10,
    999,
]

for target in test_targets:
    index = binary_search(sorted_numbers, target)
    if index != -1:
        print(f"Элемент {target} найден на индексе {index}")
    else:
        print(f"Элемент {target} не найден (результат: {index})")


# 04. Сравнение времени выполнения и построение графика
sizes = [1_000, 10_000, 50_000, 100_000, 250_000, 500_000, 1_000_000]
binary_times = []
linear_times = []
iterations = 1000

for size in sizes:
    data = list(range(size))
    targets = [random.randint(0, size) for _ in range(iterations)]

    start = time.perf_counter()
    for t in targets:
        binary_search(data, t)
    binary_times.append((time.perf_counter() - start) / iterations * 1_000_000)

    start = time.perf_counter()
    for t in targets:
        linear_search(data, t)
    linear_times.append((time.perf_counter() - start) / iterations * 1_000_000)

plt.figure(figsize=(10, 6))
plt.plot(sizes, linear_times, marker="o", label="Линейный поиск — O(n)", color="#d9534f", linewidth=2)
plt.plot(sizes, binary_times, marker="s", label="Бинарный поиск — O(log n)", color="#0275d8", linewidth=2)

plt.title("Зависимость времени выполнения поиска от размера списка")
plt.xlabel("Размер списка (количество элементов)")
plt.ylabel("Среднее время одного поиска (микросекунды, мкс)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show() 
