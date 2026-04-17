import json
from pathlib import Path

from app import DocumentProcessor


def get_input_data_directory() -> Path:
    return Path(__file__).resolve().parent / "data"


def get_output_json_path() -> Path:
    return Path(__file__).resolve().parent / "results.json"


def validate_input_data_directory(directory_path: Path) -> None:
    if not directory_path.exists():
        raise FileNotFoundError(f"Создайте папку data в корне проекта: {directory_path.parent}")

    if not any(directory_path.iterdir()):
        raise ValueError(f"Добавьте, пожалуйста, изображения СТС в папку data: {directory_path}")


def main() -> None:
    input_data_directory = get_input_data_directory()
    validate_input_data_directory(input_data_directory)

    processor = DocumentProcessor()
    temp_results = [
        result.to_dict()
        for result in processor.process_directory(input_data_directory)
    ]

    for result in temp_results:
        print(json.dumps(result, ensure_ascii=False), flush=True)

    get_output_json_path().write_text(
        json.dumps(temp_results, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
