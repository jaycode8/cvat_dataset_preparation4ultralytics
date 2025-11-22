import yaml
from pathlib import Path


def rewrite_yaml(source_path: Path, target_path: Path):
    original_yaml = source_path / 'data.yaml'
    target_yaml = target_path / 'data.yaml'

    if original_yaml.exists():
        try:
            with open(original_yaml, 'r') as f:
                data = yaml.safe_load(f)
            class_names = list(data.get("names", {}).values())
        except:
            print("Error reading original YAML. Names will be empty.")
            class_names = []
    else:
        print("Warning: data.yaml missing in source.")
        class_names = []

    new_yaml = {
        #"path": str(target_path.resolve()),
        "train": "train/images",
        "val": "val/images",
        "test": "test/images",
        "nc": len(class_names),
        "names": class_names,

        "jaycode": {
            "project": target_path.name,
            "original_source": str(source_path.resolve()),
            "description": "Dataset processed by custom JayCode split tool."
        }
    }

    with open(target_yaml, "w") as f:
        yaml.dump(new_yaml, f, sort_keys=False)

    print(f"YAML written to: {target_yaml}")
