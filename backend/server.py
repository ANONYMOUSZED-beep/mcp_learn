from fastapi import FastAPI, Request
from pydantic import BaseModel
from llama_cpp import Llama
import os

app = FastAPI()

MODEL_PATH = "./models/model.gguf"

llm = Llama(model_path=MODEL_PATH)

class Query(BaseModel):
    prompt: str

@app.post("/generate")
async def generate(query: Query):
    output = llm(query.prompt, max_tokens=200, echo=False)
    return {"response": output["choices"][0]["text"].strip()}
