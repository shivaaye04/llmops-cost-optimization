import os

MODEL_MODE = os.getenv("MODEL_MODE", "mock")  # mock = CI, real = GPU server
MODEL_PATH = os.getenv("MODEL_PATH", "models/Qwen2.5-7B-Instruct-Q4_K_M.gguf")
N_GPU_LAYERS = int(os.getenv("N_GPU_LAYERS", "-1"))
N_CTX = int(os.getenv("N_CTX", "2048"))
API_KEY = os.getenv("API_KEY", "")  # Kubernetes Secret se aayegi