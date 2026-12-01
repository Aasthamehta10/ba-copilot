from app.agents.story_generator import generate_stories

report = generate_stories()
print(f"Generated {len(report.stories)} stories\n")
for s in report.stories:
    print(f"{s.requirement_id}: {s.story}")
    for criterion in s.acceptance_criteria:
        print(f"   - {criterion}")
    print()
print("Expected 8 stories, got", len(report.stories))