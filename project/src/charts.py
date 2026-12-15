import matplotlib.pyplot as plt


def plot_releases(yearly_counts, folder):
    years = list(yearly_counts)
    counts = list(yearly_counts.values())
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(years, counts)
    ax.set(
        title="Релизы карт DDNet по годам",
        xlabel="Год релиза",
        ylabel="Число карт",
        xticks=years,
    )
    fig.savefig(folder / "01_releases_by_year.png")
    plt.close(fig)


def plot_categories(averages, folder):
    categories = list(averages)
    points = [averages[category] for category in categories]
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(categories, points)
    ax.set(
        title="Средняя награда за карту по категориям",
        xlabel="Категория",
        ylabel="Очки за первый финиш",
        ylim=(0, None),
    )
    ax.tick_params(axis="x", labelrotation=45)
    fig.savefig(folder / "02_reward_by_category.png", bbox_inches="tight")
    plt.close(fig)


def plot_distribution(maps, folder):
    points = [game_map["points"] for game_map in maps]
    fig, ax = plt.subplots()
    ax.hist(points, bins=10, edgecolor="white")
    ax.set(
        title="Распределение наград за первый финиш",
        xlabel="Очки за карту",
        ylabel="Число карт",
    )
    fig.savefig(folder / "03_reward_distribution.png")
    plt.close(fig)


def plot_stars_and_points(maps, folder):
    stars = [game_map["stars"] for game_map in maps]
    points = [game_map["points"] for game_map in maps]
    fig, ax = plt.subplots()
    ax.scatter(stars, points)
    ax.set(
        title="Звёзды и очки на картах DDNet",
        xlabel="Сложность, звёзды",
        ylabel="Очки за первый финиш",
    )
    ax.grid(axis="y", alpha=0.25)
    fig.savefig(folder / "04_stars_and_points.png")
    plt.close(fig)
