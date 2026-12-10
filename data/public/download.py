
from huggingface_hub import snapshot_download

dataset_path = snapshot_download(
    repo_id="AmineTibari/InvoiceJSON",
    repo_type="dataset"
)

print("Dataset downloaded successfully!")
print("Location:", dataset_path)


from pathlib import Path

dataset_path = Path(dataset_path)

print("Dataset folders:")
for folder in dataset_path.iterdir():
    print(folder.name)