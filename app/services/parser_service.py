from json import load
from pathlib import Path
from datetime import datetime, timezone

LOG_FOLDER = "../logs"

def parse_log_file(filename):
    if filename.endswith(".json"):
        with open(Path(LOG_FOLDER) / filename, "r") as f:
            try:
                tests = load(f)
                return {
                    "total_tests": len(tests),
                    "passed_tests": sum(1 for test in tests if test["status"] == "PASS"),
                    "failed_tests": sum(1 for test in tests if test["status"] == "FAIL"),
                    "total_duration": sum(test["duration_ms"] for test in tests),
                    "average_duration": sum(test["duration_ms"] for test in tests) / len(tests),
                }
            except Exception as e:
                return {"error": f"Error parsing JSON file: {e}"}
    elif filename.endswith(".log") or filename.endswith(".txt"):
        with open(Path(LOG_FOLDER) / filename, "r") as f:
            try:
                tests = [line.strip() for line in f.readlines()]
                return {
                    "total_tests": len(tests),
                    "passed_tests": sum(1 for test in tests if "PASS" in test),
                    "failed_tests": sum(1 for test in tests if "FAIL" in test),
                    "total_duration": sum(int(test.split("duration=")[1].split("ms")[0]) for test in tests if "duration=" in test),
                    "average_duration": sum(int(test.split("duration=")[1].split("ms")[0]) for test in tests if "duration=" in test) / len(tests),
                }
            except Exception as e:
                return {"error": f"Error parsing log file: {e}"}
    else:
        return {"error": "Incompatible File Type"}