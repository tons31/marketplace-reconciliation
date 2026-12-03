"""Conservative reconciliation for catalogs keyed by SKU and color."""
import re
import unicodedata

COLORS = dict(white="white", putih="white", black="black", hitam="black",
              red="red", merah="red")


def field(value, limit=128):
    if not isinstance(value, str) or len(value) > limit:
        return ""
    return unicodedata.normalize("NFKC", value).strip()


def normalize(value):
    value = field(value)
    if not re.fullmatch(r"[a-zA-Z0-9 ./_-]+", value):
        return ""
    return re.sub(r"[^A-Z0-9]", "", value.upper())


def color(value):
    return COLORS.get(field(value).lower())


def decision(status, candidate=None):
    return {"status": status, "id": candidate}


def validate_catalog(catalog):
    if not isinstance(catalog, list) or len(catalog) > 5000:
        raise ValueError("Expected a list of at most 5000 variants")
    seen = set()
    for item in catalog:
        if not isinstance(item, dict):
            raise ValueError("Invalid catalog row")
        identifier = item.get("id")
        if not field(identifier) or field(identifier) != identifier or identifier in seen:
            raise ValueError("Catalog IDs must be unique, nonempty canonical strings")
        if not normalize(item.get("sku")) or not color(item.get("color")):
            raise ValueError("Invalid catalog SKU or unsupported canonical color")
        seen.add(identifier)


def candidates(record, catalog):
    validate_catalog(catalog)
    key = normalize(record.get("sku")) if isinstance(record, dict) else ""
    if not key:
        return [], decision("manual_review")
    rows = [item for item in catalog if normalize(item["sku"]) == key]
    if not rows:
        return [], decision("no_match")
    if len({field(row["sku"]).upper() for row in rows}) > 1 or len(rows) > 32:
        return [], decision("manual_review")
    return rows, None


def reconcile(record, catalog, proposed_id=None):
    rows, terminal = candidates(record, catalog)
    if terminal:
        return terminal
    variant = color(record.get("color"))
    if not variant:
        return decision("manual_review")
    matches = [row for row in rows if color(row["color"]) == variant]
    if not matches:
        return decision("no_match")
    if len(matches) != 1 or proposed_id not in (None, matches[0]["id"]):
        return decision("manual_review")
    return decision("matched", matches[0]["id"])
