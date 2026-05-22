from fastapi import APIRouter, Depends, File, UploadFile
from pathlib import Path
from sqlalchemy.orm import Session
from pydantic import BaseModel

from ..models.database import get_db

from ..services.parser_service import parse_log_file
from ..services.runs_service import create_test_run

LOGS_PATH = "../logs"
ALLOWED_EXTENSIONS = {"log", "json", "txt"}

class run(BaseModel):
    id: int
    passed: int | None=None
    failed: int | None=None
    filename: str | None=None

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def does_file_exist(filename):
    file_path = Path(LOGS_PATH) / filename
    return file_path.exists()

router = APIRouter(
    prefix="/upload",
    tags=["upload"],
)

@router.post("/")
async def upload_log(db: Session = Depends(get_db), file: UploadFile = File(...)):
    if allowed_file(file.filename):
        file_path = Path(LOGS_PATH) / file.filename

        if does_file_exist(file.filename):
            return {"error": "File already exists"}

        with open(file_path, "wb") as f:
            f.write(await file.read())

        parsed_data = parse_log_file(file.filename)
        if parsed_data.get("error"):
            Path(file_path).unlink(missing_ok=True)
            return {"error": parsed_data["error"]}

        new_run = create_test_run(
            db,
            file.filename,
            parsed_data["passed_tests"],
            parsed_data["failed_tests"],
        )

        return {"filename": file.filename,
            "file-content-type": file.content_type,
            "file-path": file_path,
            "file-size": f"{file.size / (1024 * 1024):.2f} MB",
            "parsed-data": new_run
        }
    else:
        return {"error": "Incompatible File Type"}