
import yaml


import datetime
import json
import pathlib
from typing import Callable


class SaveFile:
    def __init__(self, extension: str = ".json"):
        self.extension = extension
        self.extensions: dict[str, Callable] = {
            ".json": lambda f: json.load(f),
            ".yaml": lambda f: yaml.safe_load(f)
        }
        self.savers: dict[str, Callable] = {
            ".json": lambda data, f: json.dump(data, f, indent=4),
            ".yaml": lambda data, f: yaml.safe_dump(data, f)
        }

    def generate_save_file(self) -> pathlib.Path:
        save_folder = pathlib.Path(__file__).parent / "saves"
        save_folder.mkdir(exist_ok=True)
        date_time = datetime.datetime.now().strftime('%Y%m%d_%H%M')
        return save_folder / f"save_{date_time}{self.extension}"

    def list_save_files(self) -> list[pathlib.Path]:
        save_folder = pathlib.Path(__file__).parent / "saves"
        if not save_folder.exists():
            return []

        files = []
        for ext in self.extensions.keys():
            files.extend(list(save_folder.glob(f"*{ext}")))
        return sorted(files, reverse=True)

    def show_menu(self) -> pathlib.Path | None:
        files = self.list_save_files()
        if not files:
            print("\n No save files found.")
            return None

        print("\n--- Select a Save to Load ---")
        for idx, file in enumerate(files, start=1):
            data = self.load_game(file)
            history = data.get("history", [])
            total = len(history)
            avg = sum(history) / total if total > 0 else 0
            print(f"{idx}. {file.name:25} | Rolls: {total:3} | Avg: {avg:.2f}")

        print("0. [Cancel / New Game]")

        choice_input = input("\nEnter number: ").strip()
        if choice_input.isdigit():
            choice = int(choice_input)
            if 0 < choice <= len(files):
                return files[choice - 1]
        return None

    def load_game(self, file_path: pathlib.Path) -> dict:
        ext = file_path.suffix
        loader = self.extensions.get(ext)
        if not loader:
            return {}
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return loader(f)
        except Exception as e:
            print(f"Error loading {file_path.name}: {e}")
            return {}

    def save_game(self, game_data: dict):
        full_path = self.generate_save_file()
        ext = full_path.suffix
        saver = self.savers.get(ext)

        if saver:
            with open(full_path, 'w', encoding='utf-8') as f:
                saver(game_data, f)
            print(f"\n Game saved to: {full_path.name}")
        else:
            print(f" Unsupported format: {ext}")