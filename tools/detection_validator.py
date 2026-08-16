import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Missing dependency: pip install pyyaml")
    raise


REQUIRED_FIELDS = {"id", "name", "severity", "data_source", "logic", "threshold", "triage", "tuning"}


def validate(path: Path) -> int:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    detections = data.get("detections", [])
    failures = []

    for index, detection in enumerate(detections, start=1):
        missing = REQUIRED_FIELDS - set(detection)
        if missing:
            failures.append(f"Detection {index} missing fields: {', '.join(sorted(missing))}")
        if detection.get("severity") not in {"low", "medium", "high", "critical"}:
            failures.append(f"Detection {index} has invalid severity")

    if failures:
        print("Validation failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(f"Validated {len(detections)} detections successfully.")
    return 0


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("detections/detection-catalog.yml")
    raise SystemExit(validate(target))

