# Medical Diagnosis Using Semantic Networks
This project uses semantic networks and graph-based reasoning to diagnose diseases based on input symptoms.
## Technologies
* Python
* NetworkX
* Neo4j
## Installation & Setup
1. Install Python (3.x)
2. Install required library:
   pip install neo4j networkx
3. Install Neo4j Desktop and start the database
4. Update Neo4j credentials in code:
   URI = "bolt://localhost:7687"
   USERNAME = "neo4j"
   PASSWORD = "your_password"
## How to Run
1. Load data into Neo4j:
   python load_data.py
2. Run diagnosis system:
   python diagnosis.py
3. Enter symptoms (example):
   Fever, Cough
## Output
* Predicted diseases
* Confidence score
* Explanation of results
## Note
Neo4j database is not included. Data is created dynamically using the script.
<img width="911" height="760" alt="image" src="https://github.com/user-attachments/assets/a09f827d-00de-4b8f-93a4-89efefd30440" />
<img width="1322" height="826" alt="Screenshot 2026-04-12 175513" src="https://github.com/user-attachments/assets/f936d8aa-214b-4078-91e5-d86209454ba4" />
<img width="1307" height="799" alt="Screenshot 2026-04-12 175422" src="https://github.com/user-attachments/assets/1d141a6e-8ca8-4448-bdec-001813ed725d" />
<img width="1196" height="312" alt="Screenshot 2026-04-12 175652" src="https://github.com/user-attachments/assets/6c50ea1e-4078-4c64-b02a-30f1fd28731e" />

