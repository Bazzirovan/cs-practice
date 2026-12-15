# Карты DDNet

Автор — Сергей Цопа.

Как менялось число релизов по годам и каких карт в каталоге больше всего?

В проекте использован файл `maps.csv` из официальной выгрузки от 15 декабря 2026 года. Одна строка — одна карта. Из таблицы берутся категория, звёзды, очки за первый финиш и год релиза. [Источник данных](https://ddnet.org/stats/)

## Запуск

Нужен Python 3.10 или новее. Команды выполняются из папки `project`.

```powershell
python -m pip install -r requirements.txt
python src/analysis.py
```

Программа записывает [результаты](results/answers.txt) и строит [графики](charts/). Выводы собраны в [отчёте](report.md).

[Открыть дашборд в DataLens](https://datalens.yandex/wet0hfm9kv4ce?_share_link=public) · [Снимок дашборда](dashboard/dashboard.png)
