from src.load_data import load_data
from src.analysis import save_answers


from src.analysis import (
    count_records,
    calculate_total_points,
    calculate_average_points,
    get_team_points,
    get_top_team,
    get_points_by_season,
    get_team_wins,
    get_average_positions_gained
)

data = load_data("data/source.csv")

print("=== ОБЩАЯ СТАТИСТИКА ===")

print("Количество записей:", count_records(data))
print("Общее количество очков:", calculate_total_points(data))
print("Среднее количество очков:", calculate_average_points(data))

team, points = get_top_team(data)

print("Лучшая команда:", team)
print("Её очки:", points)

print("\n=== ТОП-10 КОМАНД СЕЗОНА 2024 ===")

season_points = get_points_by_season(data, 2024)

for team, points in sorted(
    season_points.items(),
    key=lambda item: item[1],
    reverse=True
)[:10]:
    print(team, "-", points)

print("\n=== ТОП-10 КОМАНД ПО ПОБЕДАМ ===")

team_wins = get_team_wins(data)

for team, wins in sorted(
    team_wins.items(),
    key=lambda item: item[1],
    reverse=True
)[:10]:
    print(team, "-", wins)

print("\n=== СРЕДНЕЕ КОЛИЧЕСТВО ОТЫГРАННЫХ ПОЗИЦИЙ ===")

average_gained = get_average_positions_gained(data)

print(round(average_gained, 2))

print("\n=== СРАВНЕНИЕ FERRARI И MCLAREN ===")

team_a = "Ferrari"
team_b = "McLaren"

points_a = get_team_points(data).get(team_a, 0)
points_b = get_team_points(data).get(team_b, 0)

wins_a = team_wins.get(team_a, 0)
wins_b = team_wins.get(team_b, 0)

print(team_a, "- очки:", points_a, "| победы:", wins_a)
print(team_b, "- очки:", points_b, "| победы:", wins_b)

save_answers(data, "results/answers.txt")
print("\nРезультаты сохранены в results/answers.txt")