import sys
from typing import List, Dict

def parse_log_line(line: str) -> Dict[str, str]:
    parts = line.strip().split(" ", 3)
    if len(parts) < 4:
        raise ValueError("Line does not match expected log format")
    date, time, level, message = parts[0], parts[1], parts[2], parts[3]
    return {"date": date, "time": time, "level": level, "message": message}


def load_logs(file_path: str) -> List[Dict[str, str]]:
    logs = []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    try:
                        logs.append(parse_log_line(line))
                    except ValueError:
                        continue
    except FileNotFoundError:
        print(f"File not found: {file_path}")
        sys.exit(1)
    except IOError as err:
        print(f"Error reading file {file_path}: {err}")
        sys.exit(1)
    return logs


def filter_logs_by_level(logs: List[Dict[str, str]], level: str) -> List[Dict[str, str]]:
    level = level.upper()
    return [log for log in logs if log.get("level", "").upper() == level]


def count_logs_by_level(logs: List[Dict[str, str]]) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for log in logs:
        lvl = log.get("level", "").upper()
        counts[lvl] = counts.get(lvl, 0) + 1
    return counts


def display_log_counts(counts: Dict[str, int]) -> None:
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    for lvl, cnt in sorted(counts.items()):
        print(f"{lvl:<16} | {cnt}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python task3.py <logfile> [level]")
        sys.exit(1)

    path = sys.argv[1]
    desired_level = sys.argv[2] if len(sys.argv) > 2 else None

    all_logs = load_logs(path)
    counts = count_logs_by_level(all_logs)
    display_log_counts(counts)

    if desired_level:
        filtered = filter_logs_by_level(all_logs, desired_level)
        if filtered:
            print(f"\nДеталі логів для рівня '{desired_level.upper()}':")
            for entry in filtered:
                print(f"{entry['date']} {entry['time']} - {entry['message']}")
        else:
            print(f"\nНемає записів рівня '{desired_level}'.")
