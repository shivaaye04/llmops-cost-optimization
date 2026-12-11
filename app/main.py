import time
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from app import config

app = FastAPI(title="LLMOps Cost Optimization API")
llm = None

if config.MODEL_MODE == "real":
    from llama_cpp import Llama
    llm = Llama(model_path=config.MODEL_PATH,
                n_gpu_layers=config.N_GPU_LAYERS,
                n_ctx=config.N_CTX, verbose=False)


class GenerateRequest(BaseModel):
    prompt: str
    max_tokens: int = 128


@app.get("/health")
def health():
    return {"status": "ok", "mode": config.MODEL_MODE}


@app.post("/generate")
def generate(req: GenerateRequest, x_api_key: str = Header(default="")):
    if config.API_KEY and x_api_key != config.API_KEY:
        raise HTTPException(status_code=401, detail="invalid api key")
    start = time.time()
    if llm is None:
        text = f"[mock] {req.prompt}"
        tokens = len(text.split())
    else:
        out = llm(req.prompt, max_tokens=req.max_tokens)
        text = out["choices"][0]["text"]
        tokens = out["usage"]["completion_tokens"]
    return {"text": text, "tokens": tokens,
            "latency_s": round(time.time() - start, 3)}