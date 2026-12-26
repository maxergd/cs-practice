import numpy as np

# === Задание 1. Создание векторов и матриц ===
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("Задание 1:")
print("hours:", hours)
print("shape:", hours.shape, "ndim:", hours.ndim, "size:", hours.size, "dtype:", hours.dtype)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)

# === Задание 2. Индексы и срезы в векторе ===
print("\nЗадание 2:")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2-5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("Обратный порядок:", hours[::-1])

# === Задание 3. Строки и столбцы таблицы ===
temperatures = np.array((
    (12, 14, 13, 15),
    (11, 13, 16, 17),
    (10, 12, 15, 18)
))



print("\nЗадание 3:")
print("Форма:", temperatures.shape, "Измерений:", temperatures.ndim, "Элементов:", temperatures.size)
print("2-я строка, 3-й столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
print("Центральный фрагмент 2x2:\n", temperatures[0:2, 1:3])


# === Задание 4. Прямоугольные срезы ===
matrix = np.arange(1, 26).reshape(5, 5)

part1 = matrix[:3]
part2 = matrix[-2:]
part3 = matrix[:, :2]
part4 = matrix[1:4, 2:5]
part5 = matrix[3:, 3:]

print("\nЗадание 4:")
print("Первые 3 строки:\n", part1, "shape:", part1.shape)
print("Последние 2 строки:\n", part2, "shape:", part2.shape)
print("Первые 2 столбца:\n", part3, "shape:", part3.shape)
print("Строки 1-3, столбцы 2-4:\n", part4, "shape:", part4.shape)
print("Правый нижний угол 2x2:\n", part5, "shape:", part5.shape)

# === Задание 5. Изменение массива с помощью срезов ===
# Примеры из условия
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

# Основная часть задания 5
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1

# Метод .copy() нужен для создания независимой копии данных в памяти.
# Без него обычное присваивание (changed_hours = hours) создало бы ссылку на тот же массив,
# и изменения в changed_hours испортили бы исходный массив hours.

print("\nЗадание 5:")
print("changed_hours:", changed_hours)
print("Исходный hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print("changed_matrix:\n", changed_matrix)
print("Исходная matrix:\n", matrix)

# === Задание 6. Изменение формы ===
numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

# Метод reshape(3, 4) работает, так как общее число элементов сохраняется: 3 * 4 = 12 (равно длине numbers).
# Вызов reshape(5, 3) вызовет ошибку ValueError, так как для такой матрицы нужно 5 * 3 = 15 элементов, а в массиве их только 12.

print("\nЗадание 6:")
print("numbers shape:", numbers.shape)
print("table shape:", table.shape)
print("transposed shape:", transposed.shape)
