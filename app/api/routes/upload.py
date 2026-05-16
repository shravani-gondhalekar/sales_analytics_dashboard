"""File upload and database import routes."""

from __future__ import annotations

from io import BytesIO

import pandas as pd
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.sales import UploadedSale
from app.schemas.sales import UploadResponse
from app.services.cleaning_service import SalesDataValidationError, clean_sales_dataframe


router = APIRouter(prefix="/api/upload", tags=["upload"])


@router.post("/sales", response_model=UploadResponse, status_code=status.HTTP_201_CREATED)
async def upload_sales_file(file: UploadFile = File(...), db: Session = Depends(get_db)) -> UploadResponse:
    if not file.filename:
        raise HTTPException(status_code=400, detail="Please upload a valid CSV or Excel file.")

    contents = await file.read()
    raw_df = read_uploaded_file(file.filename, contents)

    try:
        cleaned_df = clean_sales_dataframe(raw_df)
    except SalesDataValidationError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    records = [
        UploadedSale(**row, source_file=file.filename)
        for row in cleaned_df.to_dict(orient="records")
    ]
    db.add_all(records)
    db.commit()

    return UploadResponse(
        message="File uploaded, cleaned, and saved successfully.",
        rows_received=len(raw_df),
        rows_saved=len(records),
        columns=list(cleaned_df.columns),
    )


def read_uploaded_file(filename: str, contents: bytes) -> pd.DataFrame:
    extension = filename.lower().split(".")[-1]
    buffer = BytesIO(contents)

    try:
        if extension == "csv":
            return pd.read_csv(buffer)
        if extension == "xlsx":
            return pd.read_excel(buffer, engine="openpyxl")
        if extension == "xls":
            return pd.read_excel(buffer, engine="xlrd")
    except ImportError as exc:
        raise HTTPException(
            status_code=400,
            detail=(
                "Excel support package is missing. Run "
                "`pip install -r requirements.txt`, then restart the server."
            ),
        ) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=f"Could not read uploaded file: {exc}") from exc

    raise HTTPException(status_code=400, detail="Only CSV, XLS, and XLSX files are supported.")
