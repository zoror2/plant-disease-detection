import os
import yaml

# Path to your merged dataset folder
dataset_path = r"C:\Users\Admin\OneDrive\Desktop\PlantProject\merged_dataset"
yaml_path = os.path.join(dataset_path, "data.yaml")

# Load class names from data.yaml
with open(yaml_path, 'r') as f:
    data_config = yaml.safe_load(f)

class_names = data_config['names']
valid_class_ids = set(range(len(class_names)))

print(f"Classes found in YAML ({len(class_names)}): {class_names}")
print(f"Valid class IDs: {valid_class_ids}\n")

# Folders to scan
image_folders = [
    os.path.join(dataset_path, "train", "images"),
    os.path.join(dataset_path, "valid", "images")
]
label_folders = [
    os.path.join(dataset_path, "train", "labels"),
    os.path.join(dataset_path, "valid", "labels")
]

# Counters
class_counts = {i: 0 for i in valid_class_ids}
missing_labels = []
invalid_ids = []

# Check images and labels
for img_folder, lbl_folder in zip(image_folders, label_folders):
    for img_file in os.listdir(img_folder):
        if not img_file.lower().endswith(('.jpg', '.jpeg', '.png')):
            continue
        
        img_name = os.path.splitext(img_file)[0]
        label_file = os.path.join(lbl_folder, img_name + ".txt")
        
        if not os.path.exists(label_file):
            missing_labels.append(img_file)
            continue
        
        with open(label_file, 'r') as lf:
            lines = lf.readlines()
            img_classes = set()
            for line in lines:
                try:
                    parts = line.strip().split()
                    if not parts:
                        continue
                    class_id = int(parts[0])
                    if class_id not in valid_class_ids:
                        invalid_ids.append((label_file, class_id))
                    img_classes.add(class_id)
                except ValueError:
                    invalid_ids.append((label_file, "non-integer"))

            for cid in img_classes:
                if cid in class_counts:
                    class_counts[cid] += 1

# Results
print("=== Dataset Check Report ===\n")
print(f"Total missing label files: {len(missing_labels)}")
if missing_labels:
    print("Missing labels for:", missing_labels)

print(f"\nTotal invalid class IDs: {len(invalid_ids)}")
if invalid_ids:
    for file, cid in invalid_ids:
        print(f"Invalid class ID '{cid}' in {file}")

print("\n=== Image Count Per Class ===")
for cid, count in class_counts.items():
    print(f"{cid} ({class_names[cid]}): {count} images")
