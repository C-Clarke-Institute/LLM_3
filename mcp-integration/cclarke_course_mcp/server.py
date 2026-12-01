from typing import Any
from fastmcp import FastMCP

from app.catalog import get_course_by_id, load_courses, search_catalog
from app.planner import create_plan

mcp = FastMCP(
    name="C-Clarke Institute Course Advisor",
    instructions=(
        "Help students discover C-Clarke Institute programs and create realistic study plans. "
        "Use the course catalog as the source of truth. Do not invent fees, exact entry requirements, "
        "accreditation details, module lists, schedules, or job guarantees. When details are missing, "
        "direct students to the official course page or institute."
    ),
)

@mcp.tool
def list_courses() -> list[dict[str, Any]]:
    """List all currently configured C-Clarke Institute courses and their key details."""
    return load_courses()

@mcp.tool
def search_courses(
    query: str = "",
    level: str = "",
    audience: str = "",
) -> list[dict[str, Any]]:
    """Search courses by subject, technology, career interest, student level, or audience.

    Examples: query='Python LLM', level='beginner', audience='school leavers'.
    """
    return search_catalog(query=query, level=level, audience=audience)

@mcp.tool
def get_course_details(course_id: str) -> dict[str, Any]:
    """Get the full catalog record for a course using its course_id."""
    course = get_course_by_id(course_id)
    if course is None:
        return {
            "error": "Course not found",
            "available_course_ids": [item["id"] for item in load_courses()]
        }
    return course

@mcp.tool
def recommend_courses(
    student_goal: str,
    current_level: str = "beginner",
    preferred_topics: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Recommend relevant courses based on a student's career goal and interests.

    Returns ranked matches with reasons. This is guidance, not an admission assessment.
    """
    preferred_topics = preferred_topics or []
    terms = (student_goal + " " + " ".join(preferred_topics)).lower()
    level = current_level.lower()
    ranked = []

    for course in load_courses():
        searchable = " ".join([
            course["name"], course["description"], course["level"],
            *course["focus_areas"], *course["audience"]
        ]).lower()
        matched = [topic for topic in course["focus_areas"] if topic.lower() in terms]
        goal_words = [word for word in terms.split() if len(word) > 3]
        score = len(matched) * 3 + sum(1 for word in goal_words if word in searchable)

        if level in {"beginner", "school leaver", "after o/l", "after a/l"} and any(
            marker in course["level"].lower() for marker in ["beginner", "career pathway"]
        ):
            score += 2

        if score > 0:
            ranked.append({
                "course": course,
                "match_score": score,
                "matched_topics": matched,
                "reason": (
                    f"This program covers relevant areas for the stated goal. "
                    f"Matching topics: {', '.join(matched) if matched else 'general course description'}."
                )
            })

    ranked.sort(key=lambda item: item["match_score"], reverse=True)
    return ranked[:5]

@mcp.tool
def create_study_plan(
    course_id: str,
    student_name: str,
    current_level: str,
    hours_per_week: int,
    duration_weeks: int,
    goal: str,
) -> dict[str, Any]:
    """Create a personalized week-by-week learning roadmap for a selected course.

    Inputs: course_id from the catalog, student's current level, available weekly study
    hours, desired plan length in weeks, and their learning or career goal.
    The generated topics are suggested planning content, not the institute's official syllabus.
    """
    if not 1 <= hours_per_week <= 60:
        return {"error": "hours_per_week must be between 1 and 60."}
    if not 1 <= duration_weeks <= 104:
        return {"error": "duration_weeks must be between 1 and 104."}
    if not student_name.strip() or not goal.strip():
        return {"error": "student_name and goal must not be empty."}

    course = get_course_by_id(course_id)
    if course is None:
        return {
            "error": "Course not found",
            "available_course_ids": [item["id"] for item in load_courses()]
        }

    return create_plan(
        course=course,
        student_name=student_name.strip(),
        current_level=current_level.strip(),
        hours_per_week=hours_per_week,
        duration_weeks=duration_weeks,
        goal=goal.strip(),
    )

@mcp.resource("cclarke://catalog")
def course_catalog_resource() -> list[dict[str, Any]]:
    """Read-only resource containing the complete C-Clarke course catalog."""
    return load_courses()

@mcp.prompt
def student_course_advisor(student_profile: str, goal: str) -> str:
    """Create a reusable advising prompt for an AI agent helping a prospective student."""
    return (
        "You are a student course advisor for C-Clarke Institute. "
        "Use the course discovery tools and catalog resource before making recommendations. "
        "Ask for missing information rather than assuming it. Explain why each recommendation fits. "
        "Do not invent fees, admissions requirements, accreditation, schedules, or job outcomes. "
        "When creating a study plan, clearly label it as an indicative plan rather than an official syllabus.\n\n"
        f"Student profile: {student_profile}\n"
        f"Student goal: {goal}\n"
        "Recommend suitable programs and explain the next step."
    )

if __name__ == "__main__":
    # Default stdio transport is suitable for local AI-agent clients.
    mcp.run()
