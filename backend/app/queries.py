from backend.app.database import get_driver

def get_all_projects_and_developers():
    driver = get_driver()
    with driver.session() as session:
        projects = session.run("MATCH (p:Project) RETURN p.id AS id, p.name AS name").data()
        developers = session.run("MATCH (d:Developer) RETURN d.id AS id, d.name AS name").data()
    driver.close()
    return {"projects": projects, "developers": developers}

def get_skill_gap(dev_id, project_id):
    driver = get_driver()
    query = """
    MATCH (p:Project {id: $project_id})-[:NEEDS_SKILL]->(requiredSkill:Skill)
    MATCH (requiredSkill)-[:REQUIRES_PREREQUISITE*0..5]->(dependency:Skill)
    MATCH (d:Developer {id: $dev_id})
    WHERE NOT (d)-[:HAS_SKILL]->(dependency)
    RETURN DISTINCT dependency.id AS id, dependency.name AS name, dependency.category AS category
    """
    with driver.session() as session:
        result = session.run(query, dev_id=dev_id, project_id=project_id)
        missing_skills = result.data()
    driver.close()
    return missing_skills