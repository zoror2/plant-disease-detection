import os
import yaml
from collections import Counter

# Path to your dataset
dataset_path = r"C:\Users\Admin\OneDrive\Desktop\PlantProject\merged_dataset"
data_yaml_path = os.path.join(dataset_path, "data.yaml")

# Load class names from data.yaml
with open(data_yaml_path, "r") as f:
    data_yaml = yaml.safe_load(f)
class_names = data_yaml["names"]

# Function to count images per class
def count_images_per_class(labels_folder):
    class_counts = Counter()
    for label_file in os.listdir(labels_folder):
        if label_file.endswith(".txt"):
            with open(os.path.join(labels_folder, label_file), "r") as f:
                for line in f:
                    class_id = int(line.strip().split()[0])
                    class_counts[class_id] += 1
    return class_counts

# Count for train and valid
splits = ["train", "valid"]
for split in splits:
    labels_folder = os.path.join(dataset_path, split, "labels")
    counts = count_images_per_class(labels_folder)
    print(f"\n=== {split.upper()} SPLIT ===")
    for class_id, count in counts.items():
        print(f"{class_names[class_id]}: {count}")
