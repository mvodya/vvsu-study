import csv
import json
import sys
from pathlib import Path


def load(path):
    with path.open(encoding="utf-8") as source:
        data = json.load(source)
    if not isinstance(data, dict):
        raise ValueError("Ожидался объект JSON")
    limit = data.get("limit")
    values = data.get("samples")
    if type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError("Поле limit: целое число от 1 до 100")
    if not isinstance(values, list) or not values:
        raise ValueError("Поле samples: нужен непустой список")
    for i, x in enumerate(values):
        if type(x) is not int or not 0 <= x <= 100:
            raise ValueError(f"samples[{i}]: нужно целое от 0 до 100")
    return limit, values


def series(values, n, limit):
    k = 0
    while k < n and values[n - 1 - k] < limit:
        k += 1
    return k


def step(state, values, limit):
    n = state["n"]
    if n == len(values):
        return "Архив исчерпан"
    x = values[n]
    state["n"] += 1
    if x >= limit:
        state["open"] = False
        state["locked"] = True
        return f"Тревога! Отклик {x}"
    return f"Отклик {x}"


def control(command, state, values, limit):
    n = state["n"]
    if command == "шаг":
        return step(state, values, limit)
    if command == "закрыть":
        state["open"] = False
        return "Экран закрыт"
    if command == "открыть":
        if not n:
            return "Отказ: нет замера"
        if state["locked"]:
            return "Отказ: блокировка"
        state["open"] = True
        return "Экран открыт"
    if command == "сброс":
        if not state["locked"]:
            return "Блокировка уже снята"
        if series(values, n, limit) < 2:
            return "Отказ: серия короче 2"
        state["locked"] = False
        return "Блокировка снята"
    return "Неизвестная команда. Введите команду из меню"


def summary(values, n, limit):
    count = sum(x >= limit for x in values[:n])
    share = 100 * count / n if n else 0
    return f"Тревожных замеров: {count} из {n} ({share:.1f} %)"


def save(path, rows):
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(
            ["Команда", "Замер", "Отклик", "Серия", "Экран", "Блокировка", "Результат"]
        )
        writer.writerows(rows)


def main():
    path = Path("data/shift.json")
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
    try:
        limit, values = load(path)
    except (OSError, ValueError) as error:
        print(f"Ошибка чтения {path}: {error}")
        return 1

    state = {"n": 0, "open": False, "locked": False}
    rows = []
    print("ФОНД   /   ПОСТ ██   /   SCP-████  «Послесвечение»")
    print(f"Зона ████   |   Замеров: {len(values)}   |   Порог: {limit}")
    print("шаг   открыть   закрыть   сброс   итог   журнал   выход")
    print("Экран закрыт. Для первого замера введите «шаг».")
    while True:
        try:
            command = input("Пульт> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if command == "выход":
            break
        if command == "итог":
            print(summary(values, state["n"], limit))
            continue
        if command == "журнал":
            try:
                save(Path("journal.csv"), rows)
                print(f"Записей в journal.csv: {len(rows)}")
            except OSError as error:
                print(f"Ошибка записи journal.csv: {error}")
            continue

        message = control(command, state, values, limit)
        n = state["n"]
        x = values[n - 1] if n else ""
        k = series(values, n, limit)
        panel = "открыт" if state["open"] else "закрыт"
        lock = "да" if state["locked"] else "нет"
        if command in ("шаг", "открыть", "закрыть", "сброс"):
            rows.append([command, n, x, k, panel, lock, message])
        print(f"{message}   |   Замер {n}/{len(values)}   |   Серия {k}")
        print(f"Экран: {panel}   |   Блокировка: {lock}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
