"""Download and validate the CLINC150 dataset."""

import json
from pathlib import Path

import requests

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Official CLINC150 dataset repository
BASE_URL = "https://raw.githubusercontent.com/clinc/oos-eval/master/data"

DATASET_FILES = [
    "data_full.json",
    "data_oos_plus.json",
]

# Expected number of samples in each dataset split
EXPECTED_SIZES = {
    "data_full.json": {
        "train": 15000,
        "val": 3000,
        "test": 4500,
        "oos_train": 100,
        "oos_val": 100,
        "oos_test": 1000,
    },
    "data_oos_plus.json": {
        "train": 15000,
        "val": 3000,
        "test": 4500,
        "oos_train": 250,
        "oos_val": 100,
        "oos_test": 1000,
    },
}


def validate_dataset(data: dict, filename: str) -> None:
    """Validate dataset splits and expected sample counts."""

    expected_sizes = EXPECTED_SIZES[filename]

    for split, expected_count in expected_sizes.items():
        if split not in data:
            raise ValueError(f"Missing split: {split}")

        actual_count = len(data[split])

        if actual_count != expected_count:
            raise ValueError(
                f"Invalid size for {split}: "
                f"expected {expected_count}, got {actual_count}"
            )

    print(f"Validation successful: {filename}")


def download_file(filename: str) -> None:
    """Download and validate a dataset file."""

    file_path = RAW_DATA_DIR / filename
    url = f"{BASE_URL}/{filename}"

    # Validate existing files without downloading again
    if file_path.exists():
        print(f"Already exists: {filename}")

        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        validate_dataset(data, filename)
        return

    print(f"Downloading: {filename}")

    # Download dataset from the official repository
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()

    # Validate before saving
    validate_dataset(data, filename)

    # Save dataset locally
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

    print(f"Downloaded successfully: {filename}")


def main() -> None:
    """Download and validate all required CLINC150 dataset files."""

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    for filename in DATASET_FILES:
        download_file(filename)

    print("Dataset download completed.")


if __name__ == "__main__":
    main()