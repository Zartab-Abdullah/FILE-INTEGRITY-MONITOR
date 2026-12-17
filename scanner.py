
import os
import hashlib
import json


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while True:
                chunk = file.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except (OSError, PermissionError) as error:
        print(f"[ERROR] {file_path}: {error}")
        return None


def scan_directory(directory):
    file_data = {}

    for root, dirs, files in os.walk(directory):
        for filename in files:
            file_path = os.path.join(root, filename)

            file_hash = calculate_hash(file_path)

            if file_hash:
                file_data[file_path] = file_hash
                print(f"[SCANNED] {file_path}")

    return file_data


def save_baseline(file_data):
    with open("baseline.json", "w") as file:
        json.dump(file_data, file, indent=4)

    print("\n[SUCCESS] Baseline saved!")


if __name__ == "__main__":
    folder = input("Enter folder path to monitor: ")

    if os.path.isdir(folder):
        results = scan_directory(folder)
        save_baseline(results)

        print(f"\nTotal files scanned: {len(results)}")

    else:
        print("[ERROR] Invalid directory!")
