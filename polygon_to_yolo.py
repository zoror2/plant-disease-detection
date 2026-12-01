import os
from collections import Counter

# Path to merged dataset
dataset_path = r"C:\Users\Admin\OneDrive\Desktop\PlantProject\merged_dataset"

# Function to convert polygon to bounding box
def polygon_to_bbox(coords):
    xs = coords[0::2]
    ys = coords[1::2]
    xmin, xmax = min(xs), max(xs)
    ymin, ymax = min(ys), max(ys)
    cx = (xmin + xmax) / 2
    cy = (ymin + ymax) / 2
    w = xmax - xmin
    h = ymax - ymin
    return [cx, cy, w, h]

# Function to process label files
def process_labels(label_dir):
    class_counts = Counter()
    for file_name in os.listdir(label_dir):
        if not file_name.endswith(".txt"):
            continue
        file_path = os.path.join(label_dir, file_name)
        new_lines = []
        with open(file_path, "r") as f:
            lines = f.readlines()
        for line in lines:
            parts = line.strip().split()
            if len(parts) < 5:
                continue  # skip invalid lines
            cls = int(parts[0])
            coords = list(map(float, parts[1:]))
            if len(coords) > 4:  # polygon format
                bbox = polygon_to_bbox(coords)
                new_line = [cls] + bbox
            else:  # already bbox
                new_line = [cls] + coords
            class_counts[cls] += 1
            new_lines.append(" ".join(map(str, new_line)))
        with open(file_path, "w") as f:
            f.write("\n".join(new_lines))
    return class_counts

# Process train and valid
total_counts = Counter()
for split in ["train", "valid"]:
    label_dir = os.path.join(dataset_path, split, "labels")
    counts = process_labels(label_dir)
    total_counts.update(counts)

# Print class distribution
print("\nClass Distribution:")
for cls_id, count in sorted(total_counts.items()):
    print(f"Class {cls_id}: {count} samples")

print("\n✅ Polygon conversion done and class distribution computed.")
