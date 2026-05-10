"""Local export helpers (masked by default)."""

from __future__ import annotations

import json
from datetime import datetime


def build_masked_profile_text(profile: dict, tags: list[str], analysis: dict) -> str:
    category_lines = [f"- {k}: {v}" for k, v in analysis.get("categories", {}).items()]
    top_freq = list(analysis.get("frequency", {}).items())[:10]
    freq_lines = [f"- {tag} ({count})" for tag, count in top_freq]

    lines = [
        "Zazouim OSINT - Masked Local Report",
        "",
        "[Profile]",
        f"Full Name: {profile.get('full_name', '-')}",
        f"NIK: {profile.get('nik', '-')}",
        f"Provider: {profile.get('provider', '-')}",
        f"Phone: {profile.get('phone', '-')}",
        f"Location: {profile.get('location', '-')}",
        f"Country: {profile.get('country', '-')}",
        f"Source: {profile.get('source_label', '-')}",
        f"Confidence: {profile.get('confidence_label', '-')}",
        f"Notes: {profile.get('notes', '-')}",
        "",
        "[Tag Summary]",
        f"Total Tags: {analysis.get('total', 0)}",
        f"Unique Tags: {analysis.get('unique', 0)}",
        "Categories:",
        *category_lines,
        "",
        "Top Frequency:",
        *freq_lines,
        "",
        "[Zazouim Note]",
        (
            "You can’t run from the neon moon. Under Khonsu’s cold light, "
            "Zazouim does not chase — it only reveals what the local dummy dataset already contains."
        ),
    ]
    return "\n".join(lines)


def export_masked_json(path: str, profile: dict, tags: list[str], analysis: dict) -> None:
    payload = {
        "exported_at": datetime.now().isoformat(),
        "privacy_mode": True,
        "record": profile,
        "tags": tags,
        "tag_analysis": analysis,
        "network": "disabled",
        "scope": "local-only dummy dataset",
    }
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, ensure_ascii=False)


def export_masked_txt(path: str, content: str) -> None:
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)
