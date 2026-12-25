"""Convert the website CV fields into RenderCV's supported profile schema."""

from pathlib import Path

import yaml

source = Path("_data/cv.yml")
target = Path("_data/cv_rendercv.yml")
data = yaml.safe_load(source.read_text(encoding="utf-8"))
cv = data["cv"]
cv["headline"] = cv.pop("label", "")

address = cv.pop("address", {})
cv["location"] = ", ".join(
    value for value in (address.get("street"), address.get("city"), address.get("region")) if value
)

summary = cv.pop("summary", None)
sections = cv.get("sections", {})

if summary:
    ordered_sections = {"Summary": [summary]}
    ordered_sections.update(sections)
    sections = ordered_sections

if "Skills" in sections:
    formatted_skills = []
    for entry in sections["Skills"]:
        label = entry.get("label") or entry.get("name", "")
        details = entry.get("details") or entry.get("keywords", "")
        if isinstance(details, list):
            details = ", ".join(details)
        formatted_skills.append({"label": label, "details": details})
    sections["Skills"] = formatted_skills

cv["sections"] = sections
target.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
