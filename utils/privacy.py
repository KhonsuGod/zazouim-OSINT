"""Privacy helpers for masked local dataset display/export."""

from __future__ import annotations


def initials(name: str) -> str:
    parts = [p for p in (name or "").replace("-", " ").split() if p]
    if not parts:
        return "N/A"
    if len(parts) == 1:
        return f"{parts[0][0].upper()}."
    return f"{parts[0][0].upper()}. {parts[-1][0].upper()}."


def mask_text(value: str, keep: int = 6) -> str:
    if not value:
        return ""
    if len(value) <= keep:
        return "*" * len(value)
    return value[:keep] + "…" + "*" * max(3, len(value) - keep)


def mask_tag(tag: str) -> str:
    tag = tag or ""
    if len(tag) <= 3:
        return "*" * len(tag)
    if len(tag) <= 6:
        return f"{tag[0]}***"
    return f"{tag[:3]}***{tag[-2:]}"


def apply_privacy_to_profile(profile: dict, privacy_on: bool) -> dict:
    data = dict(profile)
    data["privacy_mode"] = privacy_on

    if not privacy_on:
        return data

    data["full_name"] = initials(profile.get("full_name", ""))
    data["phone"] = profile.get("display_phone", "08xx-xxxx-xxxx")
    data["location"] = profile.get("generalized_location", profile.get("location", ""))
    data["notes"] = mask_text(profile.get("notes", ""), keep=7)
    data["image_private"] = True
    return data


def apply_privacy_to_tags(tags: list[str], privacy_on: bool) -> list[str]:
    if not privacy_on:
        return list(tags)
    return [mask_tag(tag) for tag in tags]
