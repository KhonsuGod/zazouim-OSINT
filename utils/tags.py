"""Tag categorization and simple frequency analysis."""

from __future__ import annotations

from collections import Counter


def categorize_tag(tag: str) -> str:
    value = (tag or "").lower()

    cert_keywords = [
        "iso",
        "sertifikasi",
        "akreditasi",
        "sbu",
        "tkdn",
        "siup",
        "legalitas",
        "konsultan",
        "training",
        "perijinan",
        "gapensi",
        "ukas",
    ]
    work_keywords = [
        "pt",
        "acs",
        "indonesia",
        "client",
        "klien",
        "cust",
        "marketing",
        "control union",
        "seo",
        "appaksi",
        "carro",
        "bfi",
        "csa",
    ]
    family_keywords = [
        "ibu",
        "bu",
        "mba",
        "mama",
        "mamah",
        "mom",
        "tante",
        "teh",
        "kak",
        "ka",
        "mm",
        "mam",
    ]
    location_keywords = ["bogor", "ciawi", "jkt", "jakarta", "petaling", "kpr", "kav"]
    alias_keywords = ["ane", "anne", "aneu", "maya", "mayasari", "robinson"]

    if any(k in value for k in cert_keywords):
        return "Certification / ISO"
    if any(k in value for k in work_keywords):
        return "Work / Organization"
    if any(k in value for k in family_keywords):
        return "Family / Honorific"
    if any(k in value for k in location_keywords):
        return "Location"
    if any(k in value for k in alias_keywords):
        return "Alias / Name"
    return "Other"


def analyze_tags(tags: list[str]) -> dict:
    frequency = Counter(tags)
    categories = {
        "Alias / Name": 0,
        "Work / Organization": 0,
        "Family / Honorific": 0,
        "Location": 0,
        "Certification / ISO": 0,
        "Other": 0,
    }

    for tag in tags:
        category = categorize_tag(tag)
        categories[category] = categories.get(category, 0) + 1

    return {
        "total": len(tags),
        "unique": len(set(tags)),
        "categories": categories,
        "frequency": dict(frequency.most_common()),
    }
