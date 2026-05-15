from fastapi import APIRouter, UploadFile, File
from pypdf import PdfReader

router = APIRouter()


@router.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    temp_path = f"temp_{file.filename}"

    with open(temp_path, "wb") as f:
        f.write(await file.read())

    reader = PdfReader(temp_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return {
        "message": "PDF uploaded successfully",
        "characters": len(text)
    }