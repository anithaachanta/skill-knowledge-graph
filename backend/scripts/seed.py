import os
import sys
from neo4j import GraphDatabase
from dotenv import load_dotenv

load_dotenv()

URI = os.getenv("COGNODB_URI")
USER = os.getenv("COGNODB_USERNAME", "cognodb")
PASSWORD = os.getenv("COGNODB_PASSWORD")

if not URI or not PASSWORD:
    print("Error: COGNODB_URI and COGNODB_PASSWORD must be configured in .env")
    sys.exit(1)

SKILLS = [
    {"id": "s1", "name": "Computer Science Basics", "category": "Core"},
    {"id": "s2", "name": "Python Fundamentals", "category": "Backend"},
    {"id": "s3", "name": "Data Structures & Algorithms", "category": "Core"},
    {"id": "s4", "name": "Machine Learning", "category": "AI"},
    {"id": "s5", "name": "Deep Learning Frameworks", "category": "AI"},
    {"id": "s6", "name": "Graph Databases & Cypher", "category": "Database"},
]

PREREQUISITES = [
    {"skill": "s2", "requires": "s1"},
    {"skill": "s3", "requires": "s1"},
    {"skill": "s4", "requires": "s2"},
    {"skill": "s4", "requires": "s3"},
    {"skill": "s5", "requires": "s4"},
]

DEVELOPERS = [
    {"id": "d1", "name": "Anitha Achanta", "experience_years": 4},
    {"id": "d2", "name": "Surya Saragada", "experience_years": 2},
]

PROJECTS = [
    {"id": "p1", "name": "AI Recommendation Platform", "status": "In Progress"},
]

DEV_SKILLS = [
    {"dev_id": "d1", "skill_id": "s2", "proficiency": "Expert"},
    {"dev_id": "d1", "skill_id": "s3", "proficiency": "Intermediate"},
    {"dev_id": "d2", "skill_id": "s1", "proficiency": "Beginner"},
]

PROJECT_SKILLS = [
    {"project_id": "p1", "skill_id": "s5"},
]

def seed_database():
    driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))
    with driver.session() as session:
        print("Clearing old graph data...")
        session.run("MATCH (n) DETACH DELETE n")

        print("Seeding skills...")
        for s in SKILLS:
            session.run("CREATE (:Skill {id: $id, name: $name, category: $category})", s)

        print("Seeding prerequisite dependencies...")
        for p in PREREQUISITES:
            session.run("""
                MATCH (s:Skill {id: $skill}), (req:Skill {id: $requires})
                CREATE (s)-[:REQUIRES_PREREQUISITE]->(req)
            """, p)

        print("Seeding developers & projects...")
        for d in DEVELOPERS:
            session.run("CREATE (:Developer {id: $id, name: $name, experience_years: $experience_years})", d)
        for pr in PROJECTS:
            session.run("CREATE (:Project {id: $id, name: $name, status: $status})", pr)

        print("Linking skills & assignments...")
        for ds in DEV_SKILLS:
            session.run("""
                MATCH (d:Developer {id: $dev_id}), (s:Skill {id: $skill_id})
                CREATE (d)-[:HAS_SKILL {proficiency: $proficiency}]->(s)
            """, ds)

        for ps in PROJECT_SKILLS:
            session.run("""
                MATCH (p:Project {id: $project_id}), (s:Skill {id: $skill_id})
                CREATE (p)-[:NEEDS_SKILL]->(s)
            """, ps)

    driver.close()
    print("Database seeding completed successfully!")

if __name__ == "__main__":
    seed_database()