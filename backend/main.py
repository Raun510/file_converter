from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
import subprocess, os

app = FastAPI()

UPLOAD = "/data/uploads"
OUTPUT = "/data/output"
os.makedirs(UPLOAD, exist_ok=True)
os.makedirs(OUTPUT, exist_ok=True)

@app.post("/convert/docx")
async def docx_to_pdf(file: UploadFile = File(...)):
    input_path = f"{UPLOAD}/{file.filename}"
    output_file = file.filename.replace(".docx", ".pdf")
    output_path = f"{OUTPUT}/{output_file}"

    with open(input_path, "wb") as f:
        f.write(await file.read())

    subprocess.run([
        "libreoffice", "--headless",
        "--convert-to", "pdf",
        "--outdir", OUTPUT,
        input_path
    ])

    return FileResponse(
        output_path,
        media_type="application/pdf",
        filename=output_file
    )

@app.post("/convert/image")
async def image_to_pdf(file: UploadFile = File(...)):
    input_path = f"{UPLOAD}/{file.filename}"
    output_file = file.filename.split(".")[0] + ".pdf"
    output_path = f"{OUTPUT}/{output_file}"

    with open(input_path, "wb") as f:
        f.write(await file.read())

    subprocess.run(["convert", input_path, output_path])

    return FileResponse(
        output_path,
        media_type="application/pdf",
        filename=output_file
    )
