import numpy as np

from charts import plot_categories, plot_distribution, plot_releases, plot_stars_and_points
from load_data import PROJECT_DIR, load_maps


def mean(values):
    return sum(values) / len(values)


def points_by_category(maps):
    groups = {}
    for game_map in maps:
        category = game_map["category"]
        if category not in groups:
            groups[category] = []
        groups[category].append(game_map["points"])
    return groups


def releases_by_year(maps):
    counts = {}
    for game_map in maps:
        year = game_map["year"]
        if year is not None:
            counts[year] = counts.get(year, 0) + 1
    return dict(sorted(counts.items()))


def summary(maps, categories, average_by_category, yearly_counts):
    points = [game_map["points"] for game_map in maps]
    category_sizes = {category: len(rewards) for category, rewards in categories.items()}
    highest_reward = max(average_by_category, key=average_by_category.get)
    biggest_category = max(category_sizes, key=category_sizes.get)

    three_star_maps = [game_map for game_map in maps if game_map["stars"] == 3]
    three_star_points = points_by_category(three_star_maps)

    # На Novice дают одно очко за звезду.
    extra_points = [game_map["points"] - game_map["stars"] for game_map in maps]

    lines = [
        f"Строк прочитано: {len(maps)}",
        f"Сумма очков по картам: {sum(points)}",
        f"Средняя награда за карту: {mean(points):.2f} очка",
        f"Максимальная средняя награда: {highest_reward} "
        f"({average_by_category[highest_reward]:.2f} очка)",
        f"Больше всего карт: {biggest_category} ({category_sizes[biggest_category]})",
        "",
        "Релизы по годам:",
    ]
    for year, count in yearly_counts.items():
        lines.append(f"  {year}: {count}")
    lines.append(f"  Без даты: {len(maps) - sum(yearly_counts.values())}")

    lines.append("")
    lines.append("Сравнение карт с тремя звёздами:")
    for category in ("Novice", "Brutal"):
        rewards = three_star_points.get(category, [])
        if rewards:
            lines.append(f"  {category}: {mean(rewards):.2f} очка, {len(rewards)} карт")
        else:
            lines.append(f"  {category}: нет карт с тремя звёздами")
    lines.append(f'Средняя разница "очки минус звёзды": {mean(extra_points):.2f} очка')
    return "\n".join(lines)


def numpy_summary(maps):
    values = np.array([game_map["points"] for game_map in maps])
    table = np.array([(game_map["stars"], game_map["points"]) for game_map in maps])
    average = values.mean()
    mask = values > average
    above_average = values[mask]
    return "\n".join([
        "NumPy",
        f"Форма массива очков: {values.shape}",
        f"Среднее: {average:.2f}. Максимум: {values.max()}.",
        f"Карт с наградой строго выше среднего: {above_average.size}",
        f"Форма таблицы «звёзды, очки»: {table.shape}",
        "Первые три строки и два столбца:",
        str(table[:3, :2]),
    ])


def main():
    maps = load_maps()
    category_points = points_by_category(maps)
    category_averages = {category: mean(points) for category, points in category_points.items()}
    yearly_counts = releases_by_year(maps)
    report = summary(maps, category_points, category_averages, yearly_counts)
    report += "\n\n" + numpy_summary(maps)

    output = PROJECT_DIR / "results" / "answers.txt"
    output.parent.mkdir(exist_ok=True)
    output.write_text(report + "\n", encoding="utf-8")
    print(report)

    chart_folder = PROJECT_DIR / "charts"
    chart_folder.mkdir(exist_ok=True)
    plot_releases(yearly_counts, chart_folder)
    plot_categories(category_averages, chart_folder)
    plot_distribution(maps, chart_folder)
    plot_stars_and_points(maps, chart_folder)


if __name__ == "__main__":
    main()
