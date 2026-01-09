
from fastapi import FastAPI, UploadFile, File
import subprocess, os

app = FastAPI()

UPLOAD = "/data/uploads"
OUTPUT = "/data/output"
os.makedirs(UPLOAD, exist_ok=True)
os.makedirs(OUTPUT, exist_ok=True)

@app.post("/convert/docx")
async def docx_to_pdf(file: UploadFile = File(...)):
    in_path = f"{UPLOAD}/{file.filename}"
    with open(in_path, "wb") as f:
        f.write(await file.read())

    subprocess.run([
        "libreoffice", "--headless",
        "--convert-to", "pdf",
        "--outdir", OUTPUT,
        in_path
    ])

    return {"status": "DOCX converted"}

@app.post("/convert/image")
async def image_to_pdf(file: UploadFile = File(...)):
    in_path = f"{UPLOAD}/{file.filename}"
    out_path = f"{OUTPUT}/output.pdf"

    with open(in_path, "wb") as f:
        f.write(await file.read())

    subprocess.run(["convert", in_path, out_path])
    return {"status": "Image converted"}

