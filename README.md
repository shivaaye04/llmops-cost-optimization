# LLMOps Cost Optimization: Qwen2.5-7B on a single T4

Serving a quantized 7B LLM cheaply, plus the deployment pipeline around it
(Docker, Kubernetes, CI/CD, secrets).

## Results (Kaggle, Tesla T4)

| Config | tok/s | VRAM (MB) | Model size | $ per 1M tokens |
|---|---|---|---|---|
| CPU only, Q4_K_M | 3.3 | - | 4.68 GB | 14.31 |
| GPU, Q4_K_M, ctx 2048 | 39.2 | 4735 | 4.68 GB | 3.73 |
| GPU, Q4_K_M, ctx 4096 | 38.5 | 4851 | 4.68 GB | 3.80 |
| GPU, Q8_0, ctx 2048 | 27.4 | 7731 | 8.10 GB | 5.33 |

- GPU vs CPU: ~11.9x faster, ~3.8x cheaper per token.
- Q4_K_M vs Q8_0: 43% faster, 39% less VRAM, 30% cheaper.
- Quality: sanity check on 3 prompts showed no clear difference
  (see results/quality_check.csv).

Cost per 1M tokens = hourly price / (tok/s x 3600) x 1,000,000.
Prices: AWS us-east-1 on-demand, g4dn.xlarge (1x T4) $0.526/hr,
c5.xlarge (4 vCPU) $0.17/hr (Dec 2026). The CPU baseline is compared
against the c5.xlarge price, which is an assumption.

## How it was measured

Model: Qwen2.5-7B-Instruct (GGUF). llama-cpp-python built with CUDA,
one T4 used, 128 new tokens, single request.
Notebook: notebooks/01_cost_optimization_kaggle.ipynb.
Data: results/benchmark_cost.csv.

## Pipeline (GitHub Actions)

1. Run tests (pytest)
2. Build Docker image
3. Create a temporary Kubernetes cluster (kind)
4. Create the Kubernetes Secret from a GitHub Actions secret
5. Deploy k8s/ manifests and wait for rollout
6. Smoke test /health and /generate
7. On push to main, push the image to GHCR

CI runs the app in mock mode (no model). Production uses real mode.

## Run locally

~~~bash
pip install -r requirements.txt
python -m pytest -q
python -m uvicorn app.main:app --port 8000
~

## Run on a GPU server (AWS g4dn)

~~~bash
pip install huggingface_hub
python scripts/download_model.py
docker build -f Dockerfile.gpu -t llm-api-gpu .
docker run --gpus all -p 8000:8000 -v $(pwd)/models:/models llm-api-gpu
~

## Security

- API key comes from a Kubernetes Secret, never from code.
- The real key lives in GitHub Actions secrets (API_KEY).
- k8s/secret.example.yaml is only a template.

## Limitations

- Benchmark is single-request; batching and concurrency are not tested.
- Quality check is small (3 prompts), not a full evaluation.
- Dockerfile.gpu and the real mode were not built or run on an AWS GPU
  (free tier). Settings were validated on Kaggle.
- CI deploys to a temporary kind cluster, not to AWS.