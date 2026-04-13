# upload.py

from neo4j import GraphDatabase
from data import diseases

URI = "bolt://localhost:7687"
USERNAME = "neo4j"
PASSWORD = "ai@project"

driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))


def upload_data():
    with driver.session() as session:

        # Clear old data
        session.run("MATCH (n) DETACH DELETE n")

        for disease, details in diseases.items():

            # Create disease node
            session.run(
                "MERGE (d:Disease {name:$name})",
                name=disease
            )

            # Create symptoms
            for symptom in details["symptoms"]:
                session.run(
                    """
                    MERGE (s:Symptom {name:$symptom})
                    MERGE (d:Disease {name:$disease})
                    MERGE (s)-[:INDICATES]->(d)
                    """,
                    symptom=symptom,
                    disease=disease
                )

            # Create treatment
            session.run(
                """
                MERGE (t:Treatment {name:$treatment})
                MERGE (d:Disease {name:$disease})
                MERGE (d)-[:TREATED_BY]->(t)
                """,
                treatment=details["treatment"],
                disease=disease
            )

    print(" Data uploaded to Neo4j!")


def test_connection():
    with driver.session() as session:
        result = session.run("RETURN 'Connected!' AS msg")
        print(result.single()["msg"])