import json
from pathlib import Path


def load_tasks(path):
    text = path.read_text(encoding="utf-8").strip()
    return json.loads(text) if text else []


if __name__ == "__main__":
    tasks = load_tasks(Path(__file__).with_name("tasks.json"))
    print(f"{len(tasks)} tasks")
    for task in tasks:
        print(task["title"])
