
from fastapi import APIRouter, UploadFile, File, HTTPException
import pandas as pd
from io import BytesIO

from backend.services.dataset_services import analyze_and_clean_dataset

router = APIRouter()


@router.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are supported")

    try:
        contents = await file.read()
        df = pd.read_csv(BytesIO(contents))

        analysis, cleaned_df = analyze_and_clean_dataset(df)

        return {
            "analysis": analysis,
            "cleaned_data": cleaned_df.to_dict(orient="records")
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
