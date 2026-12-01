import os
from collections import Counter

# Path to your dataset
dataset_path = r"C:\Users\Admin\OneDrive\Desktop\PlantProject\merged_dataset"

# Class names (make sure these match your data.yaml order)
class_names = ['ArecaPalm', 'Croton', 'Curry', 'Fiddle', 'Hibiscus', 
               'MoneyPlant', 'PeaceLily', 'Rose', 'Snake_Plant', 'Tomato']

# Count occurrences
class_counts = Counter()

# Loop through both train and valid labels
for split in ["train", "valid"]:
    labels_folder = os.path.join(dataset_path, split, "labels")
    for label_file in os.listdir(labels_folder):
        if label_file.endswith(".txt"):
            with open(os.path.join(labels_folder, label_file), "r") as f:
                for line in f:
                    class_id = int(line.strip().split()[0])
                    class_counts[class_id] += 1

# Display results
print("Image count per class (train + valid combined):")
for class_id, name in enumerate(class_names):
    print(f"{name}: {class_counts[class_id]}")
