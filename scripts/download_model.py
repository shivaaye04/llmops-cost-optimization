# GPU server par chalao: pip install huggingface_hub && python scripts/download_model.py
from huggingface_hub import hf_hub_download

REPO = "bartowski/Qwen2.5-7B-Instruct-GGUF"
FILE = "Qwen2.5-7B-Instruct-Q4_K_M.gguf"

path = hf_hub_download(repo_id=REPO, filename=FILE, local_dir="models")
print("Model saved at:", path)