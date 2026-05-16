"""Machine learning prediction routes."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.sales import PredictionHistory
from app.schemas.sales import PredictionRequest, PredictionResponse
from app.services.analytics_service import sales_dataframe
from app.services.prediction_service import forecast_sales


router = APIRouter(prefix="/api/predictions", tags=["predictions"])


@router.post("/sales", response_model=PredictionResponse)
def predict_sales(payload: PredictionRequest, db: Session = Depends(get_db)) -> dict:
    df = sales_dataframe(db)

    try:
        result = forecast_sales(df, payload.forecast_months, payload.model_name)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    db.add(
        PredictionHistory(
            model_name=result["model_name"],
            input_months=result["input_months"],
            forecast_months=payload.forecast_months,
            mae=result["mae"],
            rmse=result["rmse"],
            predicted_sales={"points": result["predictions"]},
        )
    )
    db.commit()

    return {
        "model_name": result["model_name"],
        "mae": result["mae"],
        "rmse": result["rmse"],
        "predictions": result["predictions"],
    }

