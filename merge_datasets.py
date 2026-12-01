import os
import shutil

# Paths to your datasets
datasets = {
    "cleaned": r"C:\Users\Admin\OneDrive\Desktop\PlantProject\plant-300-bb-cleaned (1)",
    "synthetic": r"C:\Users\Admin\OneDrive\Desktop\PlantProject\plant_det\Plant\synthetic",
    "real": r"C:\Users\Admin\OneDrive\Desktop\PlantProject\plant_det\Plant\real"
}

# Output merged dataset folder
merged_dir = r"C:\Users\Admin\OneDrive\Desktop\PlantProject\merged_dataset"
train_images_dir = os.path.join(merged_dir, "train", "images")
train_labels_dir = os.path.join(merged_dir, "train", "labels")
valid_images_dir = os.path.join(merged_dir, "valid", "images")
valid_labels_dir = os.path.join(merged_dir, "valid", "labels")

# Create output directories
for folder in [train_images_dir, train_labels_dir, valid_images_dir, valid_labels_dir]:
    os.makedirs(folder, exist_ok=True)

# Function to copy files with dataset prefix
def copy_files(src_images, src_labels, dst_images, dst_labels, prefix):
    if not os.path.exists(src_images) or not os.path.exists(src_labels):
        print(f"⚠️ Skipping {prefix} because folders not found.")
        return
    for img_file in os.listdir(src_images):
        src_img_path = os.path.join(src_images, img_file)
        dst_img_path = os.path.join(dst_images, f"{prefix}_{img_file}")
        shutil.copy(src_img_path, dst_img_path)
    for lbl_file in os.listdir(src_labels):
        src_lbl_path = os.path.join(src_labels, lbl_file)
        dst_lbl_path = os.path.join(dst_labels, f"{prefix}_{lbl_file}")
        shutil.copy(src_lbl_path, dst_lbl_path)
    print(f"✅ Copied from {prefix}")

# Copy from each dataset
for name, path in datasets.items():
    copy_files(os.path.join(path, "train", "images"),
               os.path.join(path, "train", "labels"),
               train_images_dir, train_labels_dir,
               name + "_train")
    copy_files(os.path.join(path, "valid", "images"),
               os.path.join(path, "valid", "labels"),
               valid_images_dir, valid_labels_dir,
               name + "_valid")

print(f"🎯 Merged dataset created at: {merged_dir}")
