# Name: Yash Kumar Singh
# Roll Number: RU-25-11630
# Unit: 4
# Question: 4.1

from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
import re


def main():
    folder = Path(__file__).resolve().parent
    source = folder / "server.log"
    messages = [
        ("INFO", "Server started successfully"),
        ("INFO", "Request completed successfully"),
        ("WARNING", "Request approaching timeout"),
        ("ERROR", "Request timed out"),
        ("INFO", "Request retry completed"),
        ("WARNING", "Server memory running low"),
        ("ERROR", "Database connection failed"),
        ("INFO", "Database connection restored"),
        ("INFO", "Request completed successfully"),
        ("WARNING", "Cache memory running low"),
    ]
    start = datetime(2026, 12, 19, 10, 0)
    with source.open("w", encoding="utf-8") as log:
        for minute, (level, message) in enumerate(messages * 2):
            stamp = (start + timedelta(minutes=minute)).isoformat()
            log.write(f"{stamp} {level} {message}\n")

    counts, words = Counter(), Counter()
    lines = total_words = characters = 0
    with source.open("r", encoding="utf-8") as log:
        for line in log:
            lines += 1
            total_words += len(line.split())
            characters += len(line)
            _, level, message = line.split(maxsplit=2)
            counts[level] += 1
            words.update(re.findall(r"\b[a-z]+\b", message.lower()))

    report = [
        "SERVER LOG REPORT",
        f"Total lines: {lines}",
        f"Total words (all fields): {total_words}",
        f"Total characters (including newlines): {characters}",
    ]
    report.extend(f"{level}: {counts[level]}" for level in ("INFO", "WARNING", "ERROR"))
    report.append("Top five words (messages only):")
    report.extend(f"{word}: {n}" for word, n in words.most_common(5))
    result = "\n".join(report) + "\n"
    with (folder / "report.txt").open("w", encoding="utf-8") as output:
        output.write(result)
    with (folder / "audit.txt").open("a", encoding="utf-8") as audit:
        audit.write(f"{datetime.now(timezone.utc).isoformat(timespec='seconds')} | Analyzed {lines} lines\n")
    print(result, end="")


if __name__ == "__main__":
    main()
