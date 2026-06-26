from fastapi import APIRouter, UploadFile, File
import tempfile
import os
from services.face_service import recognize_face

router = APIRouter()

@router.post("/recognize")
async def recognize(file: UploadFile = File(...)):

    temp = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
    temp.write(await file.read())
    temp.close()

    name, score = recognize_face(temp.name)

    os.remove(temp.name)

    return {
        "name": name,
        "confidence": float(score)
    }