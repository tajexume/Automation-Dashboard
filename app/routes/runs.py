from fastapi import APIRouter, Body, Depends, HTTPException
from sqlalchemy.orm import Session

from ..models.database import get_db
from ..services.runs_service import (
    get_test_run_by_filename,
    get_test_run_by_run_id,
    get_test_runs,
    remove_test_run,
    update_test_run,
)

LOGS_FOLDER = "../logs"

router = APIRouter(
    prefix="/runs",
    tags=["runs"]
)


@router.get("/")
async def get_runs(db: Session = Depends(get_db)):
    return get_test_runs(db)

@router.get("/{run_id}")
async def get_run(run_id: int, db: Session = Depends(get_db)):
    return get_test_run_by_run_id(db, run_id)

@router.get("/filename/{filename}")
async def get_run_by_filename(filename: str, db: Session = Depends(get_db)):
    return get_test_run_by_filename(db, filename)

@router.delete("/delete/{run_id}")
async def delete_run(run_id: int, db: Session = Depends(get_db)):
    return remove_test_run(db, run_id)

@router.patch("/{run_id}")
async def update_run(
    run_id: int,
    values: dict = Body(..., examples=[{"passed": 90, "failed": 10}]),
    db: Session = Depends(get_db),
):
    updated = update_test_run(db, run_id, values)
    if not updated:
        raise HTTPException(status_code=404, detail="Run not found")
    return updated
