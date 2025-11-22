import shutil
from pathlib import Path

def get_valid_path(prompt: str, is_source: bool = False) -> Path:
    while True:
        try:
            input_path = Path(input(prompt).strip())

            if is_source:
                if not input_path.is_dir():
                    raise FileNotFoundError(f"Source directory not found: {input_path}")
                required = ['images', 'labels']
                if not all((input_path / sub).is_dir() for sub in required):
                    raise ValueError(f"Source must contain: {', '.join(required)} directories.")
            else:
                if not input_path.parent.is_dir():
                    raise FileNotFoundError(f"Parent directory does not exist: {input_path.parent}")

            return input_path
        except Exception as e:
            print(f"Error: {e}. Try again.")


def create_target_directory(target_path: Path):
    if target_path.exists():
        shutil.rmtree(target_path)
        print(f"Warning: Existing target directory '{target_path}' deleted.")

    for split in ['train', 'val', 'test']:
        (target_path / split / 'images').mkdir(parents=True, exist_ok=True)
        (target_path / split / 'labels').mkdir(parents=True, exist_ok=True)

    print(f"Created dataset structure at: {target_path.resolve()}")
