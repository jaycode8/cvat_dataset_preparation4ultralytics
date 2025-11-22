from utils.paths import get_valid_path, create_target_directory
from utils.prepare import split_and_copy_data
from utils.yaml_writer import rewrite_yaml


def main():
    print("--- YOLO Dataset Preparation Utility ---")

    source = get_valid_path("Enter SOURCE dataset path: ", is_source=True)
    dest = get_valid_path("Enter DESTINATION path for new dataset: ", is_source=False)

    create_target_directory(dest)
    split_and_copy_data(source, dest)
    rewrite_yaml(source, dest)

    print("\n--- DONE ---")
    print(f"Final dataset ready at: {dest.resolve()}")


if __name__ == "__main__":
    main()
