
import json
import os
from datetime import datetime

BASELINE_PATH = os.path.join("data", "baseline.json")


def save_baseline(folder, file_data):
    os.makedirs("data", exist_ok=True)

    baseline = {
        "root": os.path.abspath(folder),
        "created_at": datetime.now().isoformat(),
        "files": file_data
    }

    with open(BASELINE_PATH, "w") as file:
        json.dump(baseline, file, indent=4)


def load_baseline():
    if not os.path.exists(BASELINE_PATH):
        return None

    try:
        with open(BASELINE_PATH, "r") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        return None


def compare_files(old_data, new_data):
    changes = {
        "NEW": [],
        "MODIFIED": [],
        "DELETED": [],
        "UNCHANGED": []
    }

    old_files = set(old_data)
    new_files = set(new_data)

    for path in sorted(new_files - old_files):
        changes["NEW"].append(path)

    for path in sorted(old_files - new_files):
        changes["DELETED"].append(path)

    for path in sorted(old_files & new_files):
        if old_data[path] != new_data[path]:
            changes["MODIFIED"].append(path)
        else:
            changes["UNCHANGED"].append(path)

    return changes


def save_report(changes):
    os.makedirs("reports", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"reports/report_{timestamp}.json"

    report = {
        "timestamp": datetime.now().isoformat(),
        "summary": {
            key: len(value)
            for key, value in changes.items()
        },
        "changes": changes
    }

    with open(filename, "w") as file:
        json.dump(report, file, indent=4)

    return filename
