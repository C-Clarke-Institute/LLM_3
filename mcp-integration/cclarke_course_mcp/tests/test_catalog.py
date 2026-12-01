from app.catalog import load_courses, get_course_by_id, search_catalog
from app.planner import create_plan

def test_catalog_has_six_courses():
    assert len(load_courses()) == 6

def test_get_course():
    course = get_course_by_id("ai-solution-developer")
    assert course is not None
    assert course["name"] == "AI Solution Developer"

def test_search_python():
    results = search_catalog(query="Python")
    assert any(course["id"] == "python-pcep-pcap" for course in results)

def test_plan_hours():
    course = get_course_by_id("ai-solution-developer")
    plan = create_plan(course, "Amal", "beginner", 8, 16, "Build LLM applications")
    assert plan["study_commitment"]["estimated_total_study_hours"] == 128
    assert plan["phases"]
