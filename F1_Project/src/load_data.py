import csv

def load_data(filename):
    """
    Загружает данные из CSV-файла.
    Возвращает список словарей.
    """

    data = []

    with open(filename, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            data.append(row)

    return data

if __name__ == "__main__":
    data = load_data("data/source.csv")

    print("Данные успешно загружены!")
    print("Количество записей:", len(data))
    print("Первая запись:")
    print(data[0])