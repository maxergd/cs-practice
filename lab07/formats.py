import json


def _cast_value(raw: str):
    low = raw.lower()
    if low in ("true", "yes"):
        return True
    if low in ("false", "no"):
        return False

    try:
        return int(raw)
    except ValueError:
        pass

    try:
        return float(raw.replace(",", "."))
    except ValueError:
        pass

    return raw


def csv_to_records(text: str) -> list[dict]:
    lines = [line for line in text.strip().splitlines() if line.strip()]
    if len(lines) < 2:
        return []

    headers = [h.strip() for h in lines[0].split(",")]
    records = []
    for line in lines[1:]:
        values = [v.strip() for v in line.split(",")]
        records.append(dict(zip(headers, values)))
    return records