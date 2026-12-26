import matplotlib.pyplot as plt

from load_data import load_data

def plot_team_points_by_season(data):
    """Показывает изменение очков команд по сезонам."""

    teams = ["Ferrari", "McLaren", "Red Bull"]
    seasons = sorted(set(int(row["season"]) for row in data))

    for team in teams:
        points_by_season = []

        for season in seasons:
            total_points = 0

            for row in data:
                if (
                    int(row["season"]) == season
                    and row["constructorName"] == team
                ):
                    total_points += float(row["points"])

            points_by_season.append(total_points)

        plt.plot(seasons, points_by_season, label=team)

    plt.title("Points by Season: Ferrari, McLaren and Red Bull")
    plt.xlabel("Season")
    plt.ylabel("Points")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.savefig("charts/points_by_season.png", dpi=300)
    plt.show()
    plt.close()

def plot_top_teams(data):
    """Показывает топ-10 команд по общему количеству очков."""

    team_points = {}

    for row in data:
        team = row["constructorName"]
        points = float(row["points"])

        if team not in team_points:
            team_points[team] = 0

        team_points[team] += points

    top_teams = sorted(
        team_points.items(),
        key=lambda item: item[1],
        reverse=True
    )[:10]

    names = [item[0] for item in top_teams]
    points = [item[1] for item in top_teams]

    plt.figure(figsize=(12, 6))
    plt.bar(names, points)

    plt.title("Top 10 F1 Teams by Total Points")
    plt.xlabel("Team")
    plt.ylabel("Total Points")
    plt.xticks(rotation=45)
    plt.grid(axis="y")

    plt.tight_layout()
    plt.savefig("charts/top_teams.png", dpi=300)
    plt.show()
    plt.close()

def plot_points_histogram(data):
    """Показывает распределение набранных очков."""

    points = []

    for row in data:
        points.append(float(row["points"]))

    plt.figure(figsize=(10, 6))
    plt.hist(points, bins=30)

    plt.title("Distribution of F1 Points")
    plt.xlabel("Points")
    plt.ylabel("Number of Results")
    plt.grid(axis="y")

    plt.tight_layout()
    plt.savefig("charts/points_histogram.png", dpi=300)
    plt.show()
    plt.close()

def plot_grid_vs_position(data):
    """Показывает связь стартовой и итоговой позиций."""

    grid_positions = []
    finish_positions = []

    for row in data:
        try:
            grid = int(row["grid"])
            position = int(row["position"])
        except ValueError:
            continue

        if grid > 0 and position > 0:
            grid_positions.append(grid)
            finish_positions.append(position)

    plt.figure(figsize=(10, 6))
    plt.scatter(grid_positions, finish_positions, alpha=0.4)

    plt.title("Starting Position vs Finishing Position")
    plt.xlabel("Starting Position (Grid)")
    plt.ylabel("Finishing Position")
    plt.grid(True)

    plt.tight_layout()
    plt.savefig("charts/grid_vs_position.png", dpi=300)
    plt.show()
    plt.close()

if __name__ == "__main__":
    data = load_data("data/source.csv")

    plot_team_points_by_season(data)
    plot_top_teams(data)
    plot_points_histogram(data)
    plot_grid_vs_position(data)