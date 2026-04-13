from neo4j import GraphDatabase

# 🔹 Connect to Neo4j
URI = "bolt://localhost:7687"
USERNAME = "neo4j"
PASSWORD = "ai@project"   # change this

driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))


# 🔹 Diagnosis Function
def diagnose(symptoms):
    with driver.session() as session:

        query = """
        MATCH (s:Symptom)-[:INDICATES]->(d:Disease)
        WHERE s.name IN $symptoms
        RETURN d.name AS disease, COUNT(s) AS match_count, COLLECT(s.name) AS matched_symptoms
        ORDER BY match_count DESC
        """

        result = session.run(query, symptoms=symptoms)

        print("\n Diagnosis Results:\n")

        results = []
        total_input = len(symptoms)

        for record in result:
            disease = record["disease"]
            match_count = record["match_count"]
            matched_symptoms = record["matched_symptoms"]

            confidence = round(match_count / total_input, 2)

            results.append((disease, confidence, matched_symptoms))

        # 🔹 Print Results
        for i, (disease, confidence, matched) in enumerate(results, 1):
            print(f"{i}. {disease}")
            print(f"   Confidence: {confidence}")
            print(f"   Matching Symptoms: {', '.join(matched)}")

            print("   Explanation:")
            for s in matched:
                print(f"   - {s} → indicates {disease}")

            print()

        # 🔹 Final Prediction
        if results:
            print(" Most Likely Disease:", results[0][0])


# 🔹 User Input
if __name__ == "__main__":
    user_input = input("Enter symptoms (comma separated): ")
    symptoms = [s.strip().title() for s in user_input.split(",")]

    diagnose(symptoms)

    driver.close()