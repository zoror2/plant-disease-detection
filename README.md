# Plant Disease Detection

Python utilities for preparing and inspecting plant object-detection datasets in YOLO format. The current project contains dataset preparation scripts and configuration files; it does not include a trained disease-detection model or an application.

## Setup

Use Python 3.10 or later:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Dataset images, annotations, virtual environments, caches, and model weights are excluded from Git. Obtain the datasets separately and restore their `train/images`, `train/labels`, `valid/images`, and `valid/labels` folders beneath the corresponding dataset directories. Dataset configuration files and available source documentation are included.

## Scripts

| Script | Purpose |
| --- | --- |
| `creating_valid_folder.py` | Move 20% of a source training set into a validation split. |
| `merge_datasets.py` | Combine cleaned, synthetic, and real datasets with filename prefixes. |
| `polygon_to_yolo.py` | Convert polygon annotations to YOLO bounding boxes in place. |
| `proper_splitting.py` | Create an 80/20 split grouped by each image's first annotated class. |
| `check_dataset_integrity.py` | Check missing labels, invalid class IDs, and image counts. |
| `images_per_class.py` | Count annotated objects by class for each split. |
| `total_images_number.py` | Count annotated objects by class across training and validation. |
| `visualize_annoations.py` | Display sample images with annotated bounding boxes. |

Before running a script, update its dataset paths to your local project location. The scripts currently reference `C:\Users\Admin\OneDrive\Desktop\PlantProject`. Check paths in `data.yaml` files as well.

Run an individual utility with, for example:

```powershell
python check_dataset_integrity.py
```

The validation-split utility moves files, and polygon conversion rewrites annotations. Keep a backup of source datasets before running these utilities.
