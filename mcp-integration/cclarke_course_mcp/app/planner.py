from math import ceil
from typing import Any

# These are planning templates inferred from the public-facing course summaries,
# not official module lists or a representation of the institute's approved syllabus.
TRACK_TEMPLATES = {
    "software engineering": [
        ("Programming foundations", ["Python or JavaScript fundamentals", "problem solving", "Git and GitHub"]),
        ("Web and API development", ["HTML, CSS and JavaScript", "backend fundamentals", "REST APIs"]),
        ("Databases and full-stack projects", ["SQL and data modelling", "frontend-backend integration", "build a CRUD application"]),
        ("Software engineering practices", ["testing and debugging", "clean code and design", "team workflow"]),
        ("Applied AI foundations", ["machine learning concepts", "working with model APIs", "responsible AI"]),
        ("Generative AI applications", ["LLM fundamentals", "prompt and context design", "build an LLM-powered application"]),
        ("Cloud and DevOps", ["deployment fundamentals", "containers and CI/CD", "monitoring and reliability"]),
        ("Capstone and career preparation", ["end-to-end portfolio project", "documentation and presentation", "interview preparation"]),
    ],
    "applied ai": [
        ("Python foundations", ["Python syntax and data structures", "functions and modules", "virtual environments and Git"]),
        ("Data handling", ["working with files and JSON", "Pandas fundamentals", "data cleaning and validation"]),
        ("APIs and application development", ["HTTP and REST APIs", "FastAPI fundamentals", "authentication and error handling"]),
        ("LLM foundations", ["LLM concepts and limitations", "prompt design", "structured outputs"]),
        ("Retrieval and tools", ["embeddings and vector search", "RAG fundamentals", "tool calling and agent workflows"]),
        ("AI application engineering", ["evaluation and guardrails", "logging and testing", "privacy and security"]),
        ("Deployment", ["Docker fundamentals", "cloud deployment concepts", "monitoring"]),
        ("Capstone", ["build a useful AI solution", "test and document the application", "demo and portfolio"]),
    ],
    "machine learning": [
        ("Python and mathematics foundations", ["Python for data work", "linear algebra essentials", "probability and statistics"]),
        ("Data preparation", ["data exploration", "cleaning and preprocessing", "feature engineering"]),
        ("Classical machine learning", ["regression", "classification", "clustering"]),
        ("Model evaluation", ["train-validation-test splits", "metrics and cross-validation", "error analysis"]),
        ("Deep learning", ["neural network fundamentals", "training workflows", "regularization"]),
        ("Specialist applications", ["computer vision foundations", "NLP foundations", "choose an applied use case"]),
        ("Model delivery", ["inference APIs", "model versioning", "deployment and monitoring"]),
        ("Research and capstone", ["read and summarize a paper", "reproduce a small experiment", "present project findings"]),
    ],
    "quality assurance": [
        ("Testing foundations", ["software development lifecycle", "testing principles", "test levels and types"]),
        ("Test design", ["equivalence partitioning", "boundary value analysis", "decision tables"]),
        ("Manual and API testing", ["test cases and defect reports", "HTTP and REST fundamentals", "API testing practice"]),
        ("Automation foundations", ["browser automation concepts", "Playwright setup", "locators and assertions"]),
        ("Advanced automation", ["fixtures and test data", "reliable end-to-end tests", "test reporting"]),
        ("CI/CD and quality", ["Git workflows", "CI pipeline concepts", "automated quality checks"]),
        ("Certification and capstone", ["ISTQB syllabus revision", "practice questions", "automation portfolio project"]),
    ],
    "python certification": [
        ("Python fundamentals", ["variables and data types", "operators and expressions", "input and output"]),
        ("Control flow", ["conditions", "loops", "exceptions"]),
        ("Data collections", ["strings and lists", "tuples and dictionaries", "collection operations"]),
        ("Functions and modules", ["function design", "scope and modules", "standard library"]),
        ("Object-oriented programming", ["classes and objects", "inheritance and composition", "exceptions and files"]),
        ("Exam preparation", ["PCEP topic revision", "PCAP topic revision", "timed practice questions"]),
        ("Practical Python project", ["design a small application", "test and refactor", "document the project"]),
    ],
}

def _choose_track(course: dict[str, Any]) -> str:
    course_id = course["id"]
    if course_id == "istqb-qa-program":
        return "quality assurance"
    if course_id == "python-pcep-pcap":
        return "python certification"
    if course_id == "ai-solution-developer":
        return "applied ai"
    if course_id == "artificial-intelligence-machine-learning":
        return "machine learning"
    return "software engineering"

def create_plan(
    course: dict[str, Any],
    student_name: str,
    current_level: str,
    hours_per_week: int,
    duration_weeks: int,
    goal: str,
) -> dict[str, Any]:
    track = _choose_track(course)
    template = TRACK_TEMPLATES[track]
    total_hours = hours_per_week * duration_weeks
    weeks_per_phase = max(1, ceil(duration_weeks / len(template)))

    phases = []
    week = 1
    for index, (title, topics) in enumerate(template):
        if week > duration_weeks:
            break
        end_week = min(duration_weeks, week + weeks_per_phase - 1)
        phases.append({
            "phase": index + 1,
            "title": title,
            "weeks": f"{week}-{end_week}",
            "learning_topics": topics,
            "suggested_deliverable": f"Complete a practical exercise or mini-project related to {title.lower()}."
        })
        week = end_week + 1

    return {
        "student_name": student_name,
        "recommended_course": course["name"],
        "course_url": course["url"],
        "student_current_level": current_level,
        "career_or_learning_goal": goal,
        "study_commitment": {
            "hours_per_week": hours_per_week,
            "duration_weeks": duration_weeks,
            "estimated_total_study_hours": total_hours
        },
        "phases": phases,
        "suggested_weekly_routine": {
            "concept_learning": round(hours_per_week * 0.35, 1),
            "guided_practice": round(hours_per_week * 0.40, 1),
            "project_work": round(hours_per_week * 0.20, 1),
            "review_and_reflection": round(hours_per_week * 0.05, 1)
        },
        "important_note": (
            "This is an indicative AI-generated study plan based on the public course summary. "
            "It is not the institute's official syllabus, timetable, admission decision, or guarantee "
            "of course completion. Confirm modules, prerequisites, assessments, fees, and schedules "
            "with C-Clarke Institute."
        )
    }
