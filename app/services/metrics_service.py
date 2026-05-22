from ..models.test_run import TestRun


def calculate_metrics(db):

    runs = db.query(TestRun).all()

    total_runs = len(runs)

    total_passed = sum(run.passed for run in runs)

    total_failed = sum(run.failed for run in runs)

    pass_rate = 0

    if total_passed + total_failed > 0:
        pass_rate = (
            total_passed /
            (total_passed + total_failed)
        ) * 100

    return {
        "total_runs": total_runs,
        "total_passed": total_passed,
        "total_failed": total_failed,
        "pass_rate": round(pass_rate, 2)
    }