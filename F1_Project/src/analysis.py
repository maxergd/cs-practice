def count_records(data):
    return len(data)

def calculate_total_points(data):
    total = 0

    for row in data:
        total += float(row["points"])

    return total

def calculate_average_points(data):
    if len(data) == 0:
        return 0

    return calculate_total_points(data) / len(data)

def get_team_points(data):
    team_points = {}

    for row in data:
        team = row["constructorName"]
        points = float(row["points"])

        if team not in team_points:
            team_points[team] = 0

        team_points[team] += points

    return team_points

def get_top_team(data):
    team_points = get_team_points(data)

    if len(team_points) == 0:
        return None, 0

    top_team = max(team_points, key=team_points.get)

    return top_team, team_points[top_team]

def get_points_by_season(data, season):
    team_points = {}

    for row in data:
        if int(row["season"]) == season:
            team = row["constructorName"]
            points = float(row["points"])

            if team not in team_points:
                team_points[team] = 0

            team_points[team] += points

    return team_points

def get_team_wins(data):
    team_wins = {}

    for row in data:
        if row["position"] == "1":
            team = row["constructorName"]

            if team not in team_wins:
                team_wins[team] = 0

            team_wins[team] += 1

    return team_wins

def get_average_positions_gained(data):
    """Считает среднее количество отыгранных позиций."""

    total_positions = 0
    count = 0

    for row in data:
        try:
            grid = int(row["grid"])
            position = int(row["position"])
        except ValueError:
            continue

        status = row["status"]

        if grid > 0 and position > 0:
            if status == "Finished" or status.startswith("+"):
                total_positions += grid - position
                count += 1

    if count == 0:
        return 0

    return total_positions / count


def save_answers(data, filename):
    """Сохраняет основные результаты анализа в текстовый файл."""

    team_points = get_team_points(data)
    team_wins = get_team_wins(data)

    top_team, top_points = get_top_team(data)

    average_gained = get_average_positions_gained(data)

    season_points = get_points_by_season(data, 2024)

    with open(filename, "w", encoding="utf-8") as file:
        file.write("АНАЛИЗ РЕЗУЛЬТАТОВ ФОРМУЛЫ-1\n")
        file.write("=" * 40 + "\n\n")

        file.write(f"Количество записей: {count_records(data)}\n")
        file.write(f"Общее количество очков: {calculate_total_points(data):.2f}\n")
        file.write(f"Среднее количество очков на запись: {calculate_average_points(data):.2f}\n\n")

        file.write("САМАЯ РЕЗУЛЬТАТИВНАЯ КОМАНДА\n")
        file.write(f"{top_team}: {top_points:.2f} очков\n\n")

        file.write("ТОП-10 КОМАНД ПО ПОБЕДАМ\n")

        for team, wins in sorted(
            team_wins.items(),
            key=lambda item: item[1],
            reverse=True
        )[:10]:
            file.write(f"{team}: {wins} побед\n")

        file.write("\nТОП-10 КОМАНД СЕЗОНА 2024\n")

        for team, points in sorted(
            season_points.items(),
            key=lambda item: item[1],
            reverse=True
        )[:10]:
            file.write(f"{team}: {points:.2f} очков\n")

        file.write("\nСРЕДНЕЕ ИЗМЕНЕНИЕ ПОЗИЦИИ\n")
        file.write(f"{average_gained:.2f} позиции\n")

        file.write("\nСРАВНЕНИЕ FERRARI И MCLAREN\n")

        for team in ["Ferrari", "McLaren"]:
            file.write(
                f"{team}: {team_points.get(team, 0):.2f} очков, "
                f"{team_wins.get(team, 0)} побед\n"
            )