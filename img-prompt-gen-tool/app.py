from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from preprocessing_manual import clean

app = FastAPI()

class PromptRequest(BaseModel):
    text: str

@app.get("/")
def home():
    return FileResponse("templates/index.html")

@app.post("/generate-prompt")
def generate_prompt(req: PromptRequest):
    c = clean()
    return {"prompt": c.prompt(req.text)}
