import os
import random
import shutil

# Path to your dataset
dataset_path = r"C:\Users\Admin\OneDrive\Desktop\PlantProject\plant-300-bb-cleaned (1)"
train_images_path = os.path.join(dataset_path, "train", "images")
train_labels_path = os.path.join(dataset_path, "train", "labels")

valid_images_path = os.path.join(dataset_path, "valid", "images")
valid_labels_path = os.path.join(dataset_path, "valid", "labels")

# Create valid folders if they don't exist
os.makedirs(valid_images_path, exist_ok=True)
os.makedirs(valid_labels_path, exist_ok=True)

# Get all image files
image_files = [f for f in os.listdir(train_images_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]

# Shuffle and split (80% train, 20% valid)
random.seed(42)  # fixed seed for reproducibility
random.shuffle(image_files)
split_idx = int(len(image_files) * 0.8)
valid_images = image_files[split_idx:]

# Move files to valid folder
for img in valid_images:
    label = os.path.splitext(img)[0] + ".txt"

    # Move image
    shutil.move(os.path.join(train_images_path, img), os.path.join(valid_images_path, img))
    
    # Move label if it exists
    if os.path.exists(os.path.join(train_labels_path, label)):
        shutil.move(os.path.join(train_labels_path, label), os.path.join(valid_labels_path, label))

print(f"Moved {len(valid_images)} images to 'valid' folder.")
