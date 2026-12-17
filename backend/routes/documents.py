
import os
import tempfile
import uuid
from pathlib import Path

from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from pdf_service import extract_text_from_pdf
from text_splitter import split_text_into_chunks
from vector_store import store_document_chunks

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/upload")
async def upload_document(
    session_id: str = Form(...),
    file: UploadFile = File(...)
):
    if not session_id.strip():
        raise HTTPException(
            status_code=400,
            detail="Session ID is required"
        )

    filename = Path(file.filename or "").name

    if not filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF size cannot exceed 10 MB"
        )

    document_id = str(uuid.uuid4())
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:
            temp_file.write(content)
            temp_path = temp_file.name

        extracted_text = extract_text_from_pdf(temp_path)

        if not extracted_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in the PDF"
            )

        chunks = split_text_into_chunks(extracted_text)

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="Unable to split PDF content"
            )

        store_document_chunks(
            chunks=chunks,
            document_name=filename,
            session_id=session_id,
            document_id=document_id
        )

        return {
            "message": "PDF uploaded and processed successfully",
            "document_id": document_id,
            "filename": filename,
            "total_chunks": len(chunks)
        }

    except HTTPException:
        raise

    except Exception as e:
        print("Document Upload Error:", e)
        raise HTTPException(
            status_code=500,
            detail="Unable to process the uploaded PDF"
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
        await file.close()
