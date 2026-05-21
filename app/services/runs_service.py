from pathlib import Path
from ..models.test_run import TestRun

LOGS_PATH = '../logs/'

def create_test_run(db, filename, passes, fails):
    new_run = TestRun(
        filename=filename,
        passed=passes,
        failed=fails
    )

    db.add(new_run)

    db.commit()

    db.refresh(new_run)

    return new_run

def get_test_runs(db):
    return db.query(TestRun).all()


def get_test_run_by_run_id(db, run_id):
    return db.get(TestRun, run_id)

def get_test_run_by_filename(db, filename):
    return db.query(TestRun).filter(TestRun.filename == filename).first()

def remove_test_run(db, run_id):
    run = db.get(TestRun, run_id)
    if not run:
        return None
    try:
        file_path = f'{LOGS_PATH}' + f'{run.filename}'
        Path(file_path).unlink()
    except:
        pass

    deleted = {
        "id": run.id,
        "filename": run.filename,
        "passed": run.passed,
        "failed": run.failed,
    }
    db.delete(run)
    db.commit()
    return deleted

def update_test_run(db, run_id, values=None):
    if values is None:
        values = {}

    run = db.get(TestRun, run_id)
    if not run:
        return None

    if "passed" in values:
        run.passed = values["passed"]
    if "failed" in values:
        run.failed = values["failed"]
    if "filename" in values:
        old_path = Path(LOGS_PATH) / run.filename
        new_path = Path(LOGS_PATH) / values["filename"]
        if old_path.exists():
            old_path.rename(new_path)
        run.filename = values["filename"]

    db.commit()
    db.refresh(run)
    return run
