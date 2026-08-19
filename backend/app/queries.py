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

    with driver.session() as session:

        # 1. Get all skills required by the project,
        #    including their prerequisites
        required_result = session.run("""
            MATCH (p:Project {id: $project_id})-[:NEEDS_SKILL]->(requiredSkill:Skill)
            MATCH (requiredSkill)-[:REQUIRES_PREREQUISITE*0..5]->(skill:Skill)
            RETURN DISTINCT
                skill.id AS id,
                skill.name AS name,
                skill.category AS category
        """, project_id=project_id)

        required_skills = required_result.data()

        # 2. Get skills the developer already has
        owned_result = session.run("""
            MATCH (d:Developer {id: $dev_id})-[:HAS_SKILL]->(skill:Skill)
            RETURN skill.id AS id
        """, dev_id=dev_id)

        owned_skills = {
            record["id"]
            for record in owned_result
        }

        # 3. Get all prerequisites of skills the developer already has
        prerequisite_result = session.run("""
            MATCH (d:Developer {id: $dev_id})-[:HAS_SKILL]->(skill:Skill)
            MATCH (skill)-[:REQUIRES_PREREQUISITE*0..5]->(prerequisite:Skill)
            RETURN DISTINCT prerequisite.id AS id
        """, dev_id=dev_id)

        satisfied_prerequisites = {
            record["id"]
            for record in prerequisite_result
        }

    driver.close()

    # 4. A skill is satisfied if the developer already has it
    #    OR it is a prerequisite of a skill they already have.
    satisfied_skills = owned_skills | satisfied_prerequisites

    # 5. Return only the missing skills
    missing_skills = [
        skill
        for skill in required_skills
        if skill["id"] not in satisfied_skills
    ]

    return missing_skills