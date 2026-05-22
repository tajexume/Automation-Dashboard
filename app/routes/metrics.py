from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from pathlib import Path

from ..models.database import get_db
from ..services.metrics_service import calculate_metrics
from ..core.templates import templates

router = APIRouter(
    prefix="/metrics",
    tags=["metrics"],
)


@router.get("/", response_class=HTMLResponse)
async def metrics_dashboard(request: Request, db: Session=Depends(get_db)):

    metrics = calculate_metrics(db)
   
    context = {
    "request": request,
    "metrics": metrics
   }

    return templates.TemplateResponse(
        request={
            "request": request           
        },
        name='metrics.html',
        context= context
    )