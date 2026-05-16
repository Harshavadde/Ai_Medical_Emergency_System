from fastapi import APIRouter
from fastapi import UploadFile, File

import shutil
import os

from ai.llm.rag_pipeline import process_pdf

router = APIRouter()

UPLOAD_DIR = "rag_data/documents"

@router.post("/upload-pdf")
async def upload_pdf(
    file: UploadFile = File(...)
):

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    chunks = process_pdf(file_path)

    return {
        "message": "PDF processed",
        "chunks": chunks
    }