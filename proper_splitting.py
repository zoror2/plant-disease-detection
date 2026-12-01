import os
import shutil
import random
from collections import defaultdict
import yaml

# === CONFIG ===
source_dataset = r"C:\Users\Admin\OneDrive\Desktop\PlantProject\merged_dataset"
target_dataset = r"C:\Users\Admin\OneDrive\Desktop\PlantProject\merged_dataset_balanced"
split_ratio = 0.8  # 80% train, 20% valid

# Load class names from YAML
yaml_path = os.path.join(source_dataset, "data.yaml")
with open(yaml_path, 'r') as f:
    data_yaml = yaml.safe_load(f)
class_names = data_yaml["names"]

# Gather all images by class
images_by_class = defaultdict(list)
labels_dir_train = os.path.join(source_dataset, "train", "labels")
labels_dir_valid = os.path.join(source_dataset, "valid", "labels")

for phase in ["train", "valid"]:
    img_dir = os.path.join(source_dataset, phase, "images")
    lbl_dir = os.path.join(source_dataset, phase, "labels")
    for label_file in os.listdir(lbl_dir):
        if not label_file.endswith(".txt"):
            continue
        label_path = os.path.join(lbl_dir, label_file)
        with open(label_path, 'r') as lf:
            lines = lf.readlines()
            if not lines:
                continue
            first_class_id = int(lines[0].strip().split()[0])  # assume one main class per image
            img_file = label_file.replace(".txt", ".jpg")
            img_path = os.path.join(img_dir, img_file)
            if not os.path.exists(img_path):
                img_file = label_file.replace(".txt", ".png")
                img_path = os.path.join(img_dir, img_file)
            if os.path.exists(img_path):
                images_by_class[first_class_id].append((img_path, label_path))

# Create balanced split folder structure
for phase in ["train", "valid"]:
    os.makedirs(os.path.join(target_dataset, phase, "images"), exist_ok=True)
    os.makedirs(os.path.join(target_dataset, phase, "labels"), exist_ok=True)

# Split and copy
for class_id, items in images_by_class.items():
    random.shuffle(items)
    train_count = int(len(items) * split_ratio)
    train_items = items[:train_count]
    valid_items = items[train_count:]

    for img_path, lbl_path in train_items:
        shutil.copy(img_path, os.path.join(target_dataset, "train", "images", os.path.basename(img_path)))
        shutil.copy(lbl_path, os.path.join(target_dataset, "train", "labels", os.path.basename(lbl_path)))

    for img_path, lbl_path in valid_items:
        shutil.copy(img_path, os.path.join(target_dataset, "valid", "images", os.path.basename(img_path)))
        shutil.copy(lbl_path, os.path.join(target_dataset, "valid", "labels", os.path.basename(lbl_path)))

# Copy data.yaml to new dataset
new_yaml_path = os.path.join(target_dataset, "data.yaml")
with open(new_yaml_path, 'w') as f:
    yaml.dump(data_yaml, f)

print(f"Balanced dataset created at: {target_dataset}")
