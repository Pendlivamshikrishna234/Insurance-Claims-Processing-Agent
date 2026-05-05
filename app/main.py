from fastapi import FastAPI, UploadFile, File
import shutil
import os

from app.extractor import extract_text, extract_fields
from app.validator import find_missing_fields
from app.router import route_claim

app = FastAPI(title="Insurance Claims Agent")

UPLOAD_DIR = "temp"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/process-claim")
async def process_claim(file: UploadFile = File(...)):
    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Step 1: Extract text
    text = extract_text(file_path)

    # Step 2: Extract structured fields
    data = extract_fields(text)

    # Step 3: Validate
    missing_fields = find_missing_fields(data)

    # Step 4: Route claim
    route, reason = route_claim(data, missing_fields)

    return {
        "extractedFields": data,
        "missingFields": missing_fields,
        "recommendedRoute": route,
        "reasoning": reason
    }