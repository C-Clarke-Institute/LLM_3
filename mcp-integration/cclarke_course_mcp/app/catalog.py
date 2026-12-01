import json
from pathlib import Path
from typing import Any

_CATALOG_PATH = Path(__file__).parent / "data" / "courses.json"

def load_courses() -> list[dict[str, Any]]:
    with _CATALOG_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)

def get_course_by_id(course_id: str) -> dict[str, Any] | None:
    return next((course for course in load_courses() if course["id"] == course_id), None)

def search_catalog(query: str = "", level: str = "", audience: str = "") -> list[dict[str, Any]]:
    terms = [term.strip().lower() for term in query.split() if term.strip()]
    level_term = level.strip().lower()
    audience_term = audience.strip().lower()
    results = []

    for course in load_courses():
        searchable = " ".join([
            course["name"], course["category"], course["level"],
            course["description"], *course["focus_areas"], *course["audience"]
        ]).lower()

        if terms and not all(term in searchable for term in terms):
            continue
        if level_term and level_term not in course["level"].lower():
            continue
        if audience_term and not any(audience_term in item.lower() for item in course["audience"]):
            continue
        results.append(course)

    return results
