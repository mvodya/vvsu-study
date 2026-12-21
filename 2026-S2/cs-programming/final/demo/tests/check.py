"""Проверка пульта через стандартный ввод в отдельном каталоге."""

import csv
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "data/shift.json"
COMMANDS = (ROOT / "tests/session.txt").read_text(encoding="utf-8")
REFERENCE = ROOT / "evidence/journal.csv"


def run(folder, commands, path=ARCHIVE, code=0):
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(ROOT / "main.py"), str(path)],
        input=commands,
        cwd=folder,
        timeout=5,
        capture_output=True,
        encoding="utf-8",
    )
    if result.returncode != code:
        raise AssertionError(result.stdout + result.stderr)
    return result.stdout


def records(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def check():
    with TemporaryDirectory() as directory:
        folder = Path(directory)
        output = folder / "journal.csv"
        log = run(folder, COMMANDS)
        rows = records(output)
        labels = ("Экран", "Блокировка", "Серия")
        cases = [
            (2, ("открыт", "нет", "1")),
            (3, ("закрыт", "да", "0")),
            (5, ("закрыт", "да", "1")),
            (7, ("закрыт", "нет", "2")),
            (8, ("открыт", "нет", "2")),
            (10, ("закрыт", "да", "0")),
            (13, ("закрыт", "нет", "2")),
        ]
        for i, expected in cases:
            actual = tuple(rows[i - 1][key] for key in labels)
            assert actual == expected, (i, expected, actual)
            print(f"Запись {i:2}: {', '.join(actual)}")
        assert len(rows) == 13 and rows == records(REFERENCE)
        assert "Тревожных замеров: 2 из 8 (25.0 %)" in log
        assert "Записей в journal.csv: 13" in log

        log = run(
            folder, "итог\nоткрыть\nошибка\n  ШаГ  \nоткрыть\nзакрыть\nжурнал\nвыход\n"
        )
        assert "0 из 0 (0.0 %)" in log and "Неизвестная команда" in log
        rows = records(output)
        assert rows[0]["Результат"] == "Отказ: нет замера"
        assert len(rows) == 4 and rows[-1]["Экран"] == "закрыт"

        sequence = "шаг\nшаг\nоткрыть\n" + "шаг\n" * 7
        run(folder, sequence + "журнал\nвыход\n")
        rows = records(output)
        assert rows[2]["Результат"] == "Отказ: блокировка"
        assert rows[-1]["Результат"] == "Архив исчерпан"
        assert rows[-1]["Замер"] == "8" and rows[-1]["Серия"] == "2"
        assert rows[-1]["Блокировка"] == "да"

        copy = folder / "copy.json"
        data = json.loads(ARCHIVE.read_text(encoding="utf-8"))
        del data["limit"]
        copy.write_text(json.dumps(data), encoding="utf-8")
        assert "Поле limit" in run(folder, "", copy, code=1)
        for damaged in (
            "{",
            "[]",
            '{"limit": 1, "samples": [true]}',
            '{"limit": 70, "samples": []}',
        ):
            copy.write_text(damaged, encoding="utf-8")
            assert "Ошибка чтения" in run(folder, "", copy, code=1)
        assert records(output) == rows

        copy.write_text('{"limit": 1, "samples": [0, 1, 0, 1, 0]}', encoding="utf-8")
        log = run(folder, "шаг\n" * 5 + "сброс\nитог\nвыход\n", copy)
        assert "серия короче 2" in log and "2 из 5 (40.0 %)" in log
        output.unlink()
        output.mkdir()
        log = run(folder, "журнал\nшаг\nвыход\n")
        assert "Ошибка записи" in log and "Отклик 18" in log
    print("Все проверки пройдены")


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Для проверки запустите Python без оптимизации")
    check()
