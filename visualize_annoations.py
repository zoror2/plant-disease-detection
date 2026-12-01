import os
import random
import cv2
import matplotlib.pyplot as plt

# Paths (change to your merged_dataset path)
dataset_path = r"C:\Users\Admin\OneDrive\Desktop\PlantProject\merged_dataset"
images_dir = os.path.join(dataset_path, "train", "images")  # You can also check valid/images
labels_dir = os.path.join(dataset_path, "train", "labels")

# Class names from your dataset
class_names = ['ArecaPalm', 'Croton', 'Curry', 'Fiddle', 'Hibiscus', 'MoneyPlant', 'PeaceLily', 'Rose', 'Snake_Plant', 'Tomato']

# Number of random samples to check
num_samples = 5

# Get all images
image_files = [f for f in os.listdir(images_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
random_samples = random.sample(image_files, min(num_samples, len(image_files)))

for img_file in random_samples:
    img_path = os.path.join(images_dir, img_file)
    label_path = os.path.join(labels_dir, os.path.splitext(img_file)[0] + ".txt")

    img = cv2.imread(img_path)
    if img is None:
        print(f"⚠️ Could not read {img_path}")
        continue

    h, w, _ = img.shape

    # Draw bounding boxes
    if os.path.exists(label_path):
        with open(label_path, "r") as f:
            for line in f.readlines():
                parts = line.strip().split()
                if len(parts) != 5:
                    continue
                class_id, x_center, y_center, width, height = map(float, parts)
                x_center *= w
                y_center *= h
                width *= w
                height *= h

                x1 = int(x_center - width / 2)
                y1 = int(y_center - height / 2)
                x2 = int(x_center + width / 2)
                y2 = int(y_center + height / 2)

                color = (0, 255, 0)
                cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
                cv2.putText(img, class_names[int(class_id)], (x1, y1 - 5),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    # Convert BGR to RGB for matplotlib
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    plt.imshow(img_rgb)
    plt.title(img_file)
    plt.axis("off")
    plt.show()
