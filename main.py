# main.py

from upload import upload_data, test_connection

def main():
    print("Connecting to Neo4j...")

    test_connection()

    print("Uploading data...")

    upload_data()

    print("Done! Now open Neo4j Browser and run:")
    print("MATCH (n)-[r]->(m) RETURN n,r,m")


if __name__ == "__main__":
    main()