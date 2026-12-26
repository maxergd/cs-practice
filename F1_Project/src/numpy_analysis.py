import numpy as np

from load_data import load_data

def analyze_with_numpy(data):
    """Выполняет анализ данных Формулы-1 с помощью NumPy."""

    # Создаём список очков и количества кругов
    points = []
    laps = []

    for row in data:
        points.append(float(row["points"]))
        laps.append(float(row["laps"]))

    # Преобразуем списки в массивы NumPy
    points_array = np.array(points)
    laps_array = np.array(laps)

    print("=== АНАЛИЗ NUMPY ===")

    # Размер массива
    print("\nРазмер массива очков:")
    print(points_array.shape)

    # Среднее и максимальное значение
    average_points = np.mean(points_array)
    maximum_points = np.max(points_array)

    print("\nСреднее количество очков:", round(average_points, 2))
    print("Максимальное количество очков:", maximum_points)

    # Маска: выбираем значения выше среднего
    mask = points_array > average_points
    above_average = points_array[mask]

    print("\nКоличество результатов выше среднего:")
    print(len(above_average))

    print("\nПервые 10 результатов выше среднего:")
    print(above_average[:10])

    # Создаём двумерный массив
    data_array = np.column_stack((points_array, laps_array))

    print("\n=== ДВУМЕРНЫЙ МАССИВ ===")

    print("Размер массива:")
    print(data_array.shape)

    print("\nПервые 5 строк массива:")
    print(data_array[:5])

if __name__ == "__main__":
    data = load_data("data/source.csv")
    analyze_with_numpy(data)