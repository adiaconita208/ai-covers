from fastapi import FastAPI, UploadFile, Form
from fastapi.responses import FileResponse
import shutil
import os

app = FastAPI()

@app.post("/generate")
async def generate_cover(audio: UploadFile, voice: str = Form(...)):
    input_path = "audio/input.wav"
    output_path = "audio/output.wav"

    # Salvează fișierul primit
    with open(input_path, "wb") as f:
        shutil.copyfileobj(audio.file, f)

    # Aici ai rula comanda AI (de exemplu RVC / so-vits)
    # Exemplu fake — tu înlocuiești cu comanda reală de inferență:
    os.system(f"cp {input_path} {output_path}")  # fake inferență

    return FileResponse(output_path, media_type="audio/wav")