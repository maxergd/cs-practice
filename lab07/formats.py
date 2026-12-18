import json


import math

def _cast_value(raw: str):
    low = raw.lower()
    if low in ("true", "yes"):
        return True
    if low in ("false", "no"):
        return False

    if "_" not in raw:
        try:
            return int(raw)
        except ValueError:
            pass

        try:
            val = float(raw)
            if math.isfinite(val):
                return val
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

def parse_settings(lines: list[str]) -> dict:
    result = {}
    current_list_key = None

    for line in lines:
        clean = line.split("#", 1)[0].strip()
        if not clean:
            continue

        if clean.startswith("-") and current_list_key is not None:
            item = clean[1:].strip()
            result[current_list_key].append(_cast_value(item))
        elif ":" in clean:
            key, val = clean.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val == "":
                result[key] = []
                current_list_key = key
            else:
                result[key] = _cast_value(val)
                current_list_key = None

    return result


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    merged = []
    for row in rows:
        lookup_val = row.get(key)
        if lookup_val in extra:
            merged.append({**extra[lookup_val], **row})
        else:
            merged.append(row.copy())
    return merged


def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)