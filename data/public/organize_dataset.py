
from pathlib import Path
import shutil

# Your project directory
ROOT = Path(__file__).resolve().parents[2]

# Downloaded Hugging Face dataset
DATASET_PATH = Path(
    r"C:\Users\yasmine\.cache\huggingface\hub\datasets--AmineTibari--InvoiceJSON\snapshots\85e929b2cbdb6ce3dcadd0d695d2ec422a141bb8"
)

# Destination folders
DOCUMENTS_DIR = ROOT / "data" / "public" / "documents"
LABELS_DIR = ROOT / "data" / "public" / "source_labels"

DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)
LABELS_DIR.mkdir(parents=True, exist_ok=True)

images_dir = DATASET_PATH / "images"
json_dir = DATASET_PATH / "json"

count = 0

for image in sorted(images_dir.glob("*.jpg")):

    annotation = json_dir / f"{image.stem}.json"

    # Only copy documents that have matching annotations
    if not annotation.exists():
        continue

    if count >= 50:
        break

    name = f"pub_{count + 1:04d}"

    shutil.copy2(image, DOCUMENTS_DIR / f"{name}.jpg")
    shutil.copy2(annotation, LABELS_DIR / f"{name}.json")

    count += 1

print(f"Successfully copied {count} invoice pairs.")

print("Images:", len(list(DOCUMENTS_DIR.glob("*.jpg"))))
print("Annotations:", len(list(LABELS_DIR.glob("*.json"))))
