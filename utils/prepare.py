import os
import shutil
import random
from pathlib import Path
from typing import List

from config import TRAIN_RATIO, VAL_RATIO, TEST_RATIO


def split_and_copy_data(source_path: Path, target_path: Path):

    images_dir_src = source_path / 'images' / 'train'
    labels_dir_src = source_path / 'labels' / 'train'

    if not images_dir_src.is_dir() or not labels_dir_src.is_dir():
        print("FATAL ERROR: Source training directories missing:")
        print(f"Images: {images_dir_src}")
        print(f"Labels: {labels_dir_src}")
        return

    valid_ext = ('.jpg', '.jpeg', '.png')
    all_images = [f for f in os.listdir(images_dir_src) if f.lower().endswith(valid_ext)]
    random.shuffle(all_images)

    total = len(all_images)
    if total == 0:
        print("FATAL ERROR: No images found in images/train")
        return

    train_end = int(total * TRAIN_RATIO)
    val_end = train_end + int(total * VAL_RATIO)

    train_files = all_images[:train_end]
    val_files = all_images[train_end:val_end]
    test_files = all_images[val_end:]

    print(f"SPLIT: Train={len(train_files)}, Val={len(val_files)}, Test={len(test_files)}")

    def copy_group(files: List[str], split: str):
        for filename in files:
            img_src = images_dir_src / filename
            lbl_src = labels_dir_src / f"{Path(filename).stem}.txt"

            img_dst = target_path / split / 'images' / filename
            lbl_dst = target_path / split / 'labels' / f"{Path(filename).stem}.txt"

            shutil.copy(img_src, img_dst)
            if lbl_src.exists():
                shutil.copy(lbl_src, lbl_dst)

    copy_group(train_files, "train")
    copy_group(val_files, "val")
    copy_group(test_files, "test")

    print("Data splitting and copying complete.")
