# Skill Knowledge Graph

A graph-based web application that identifies skill gaps between a developer's existing skills and the skills required by a target project.

The application uses CognoDB as the graph database and performs multi-hop prerequisite traversal using openCypher.

## Live Demo

https://skill-knowledge-graph.vercel.app/

## GitHub Repository

https://github.com/anithaachanta/skill-knowledge-graph

---

## Problem Statement

In software development teams, assigning developers to projects requires understanding whether a developer has the skills required by a project.

A simple skill-to-developer lookup is not always enough because skills can have prerequisite relationships.

For example:

Deep Learning Frameworks
        |
        v
Machine Learning
        |
        v
Python Fundamentals
        |
        v
Computer Science Basics

This application uses a graph database to traverse these relationships and identify the missing skills required for a developer to work on a particular project.

---

## Why a Graph Database?

This application is relationship-oriented.

The important information is not only the individual developers, projects, and skills, but also how they are connected.

The graph contains relationships such as:

- Developer HAS_SKILL Skill
- Project NEEDS_SKILL Skill
- Skill REQUIRES_PREREQUISITE Skill

For example:

Project
  |
  | NEEDS_SKILL
  v
Deep Learning Frameworks
  |
  | REQUIRES_PREREQUISITE
  v
Machine Learning
  |
  | REQUIRES_PREREQUISITE
  v
Python Fundamentals

Finding multi-hop prerequisite relationships is natural with a graph database.

A relational database could represent the same information using multiple tables and joins, but recursive prerequisite traversal would require more complex queries.

CognoDB allows the application to directly traverse these relationships using openCypher.

---

## Graph Data Model

The application contains three main node types:

### Developer

Properties:

- id
- name
- experience_years

### Project

Properties:

- id
- name
- status

### Skill

Properties:

- id
- name
- category

### Relationships

#### HAS_SKILL

Connects a Developer to a Skill.

Property:

- proficiency

#### NEEDS_SKILL

Connects a Project to a Skill required for the project.

#### REQUIRES_PREREQUISITE

Connects a Skill to another Skill that is required as a prerequisite.

### Graph Structure

```text
Developer
    |
    | HAS_SKILL
    | {proficiency}
    v
  Skill
    |
    | REQUIRES_PREREQUISITE
    v
  Skill


Project
    |
    | NEEDS_SKILL
    v
  Skill


### Technology Stack

- **Frontend:** React, Vite, JavaScript
- **Backend:** Python, FastAPI
- **Database:** CognoDB
- **Query Language:** openCypher
- **Database Driver:** Neo4j Python Driver
- **Frontend Deployment:** Vercel
- **Backend Deployment:** Render

## Project Structure

```text
skill-knowledge-graph/
│
├── backend/
│   ├── app/
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── queries.py
│   │   └── test_db.py
│   ├── seed.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── ...
│   ├── package.json
│   └── ...
│
├── .gitignore
└── README.md



Features
Developer and project selection
Skill-gap analysis
Multi-hop prerequisite traversal
Graph-based skill relationships
REST API using FastAPI
CognoDB cloud database integration
Loading and error states
Deployed frontend and backend
Data Model
Nodes

Developer

id
name
experience_years

Project

id
name
status

Skill

id
name
category
Relationships
Developer ──HAS_SKILL──> Skill


Project ──NEEDS_SKILL──> Skill


Skill ──REQUIRES_PREREQUISITE──> Skill

HAS_SKILL also contains the developer's proficiency.

Seed Data

The database is populated using the included seed script.

Developers
Anitha Achanta
Surya Saragada
Project
AI Recommendation Platform
Skills
Computer Science Basics
Python Fundamentals
Data Structures & Algorithms
Machine Learning
Deep Learning Frameworks
Graph Databases & Cypher
Skill Prerequisites
Python Fundamentals
        ↓
Computer Science Basics


Data Structures & Algorithms
        ↓
Computer Science Basics


Machine Learning
        ↓
Python Fundamentals
        ↓
Data Structures & Algorithms


Deep Learning Frameworks
        ↓
Machine Learning
Graph Queries
Get Projects
MATCH (p:Project)
RETURN p.id AS id, p.name AS name
Get Developers
MATCH (d:Developer)
RETURN d.id AS id, d.name AS name
Find Project Requirements
MATCH (p:Project)-[:NEEDS_SKILL]->(s:Skill)
RETURN p.id AS project_id,
       s.id AS skill_id,
       s.name AS skill_name
Multi-Hop Skill Traversal
MATCH (p:Project {id: $project_id})-[:NEEDS_SKILL]->(requiredSkill:Skill)
MATCH (requiredSkill)-[:REQUIRES_PREREQUISITE*0..5]->(skill:Skill)
RETURN DISTINCT
    skill.id AS id,
    skill.name AS name,
    skill.category AS category

The *0..5 pattern allows the query to traverse multiple prerequisite levels.

API Endpoints
Method	Endpoint	Description
GET	/	API health check
GET	/api/initial-data	Returns developers and projects
GET	/api/skill-gap	Calculates skill gaps

Example:

/api/skill-gap?dev_id=d1&project_id=p1
Environment Variables

The database credentials are stored using environment variables.

COGNODB_URI=your_cognodb_uri
COGNODB_USERNAME=cognodb
COGNODB_PASSWORD=your_password

The .env file is excluded from Git using .gitignore.

Local Setup
Backend

Create and activate a virtual environment:

python -m venv .venv

Install dependencies:

pip install -r backend/requirements.txt

Start the FastAPI server:

uvicorn backend.app.main:app --reload
Frontend

Open a new terminal:

cd frontend

Install dependencies:

npm install

Start the application:

npm run dev
Application Workflow
Select a developer.
Select a target project.
Click Analyze Skill Gap.
FastAPI receives the request.
The backend queries CognoDB.
The graph traverses skill prerequisites.
Missing skills are returned to the frontend.
The results are displayed to the user.


Example Result

For:

Developer: Anitha Achanta
Project: AI Recommendation Platform

The application identifies missing skills such as:

Deep Learning Frameworks
Machine Learning

These results are obtained through graph traversal of the project's required skills and their prerequisites.

Error Handling

The application provides:

Loading state while data is being fetched
Error message when the backend cannot be reached
Backend exception handling for database/API failures
Empty-state handling when no skill gaps are found
Deployment
Frontend

https://skill-knowledge-graph.vercel.app/

Backend

https://skill-knowledge-graph.onrender.com/

Database

CognoDB Cloud

Screenshots
Application

![Skill Knowledge Graph Application] (images/ss-home.png)

Skill Gap Analysis
 ![Skill Gap Analysis Results]  (images/ss-skill-png)

Author

Anitha Achanta

GitHub:
https://github.com/anithaachanta