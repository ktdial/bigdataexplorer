import streamlit as st
from neo4j import GraphDatabase

# --- App Title ---
st.title("Big Data Explorer – Neo4j Edition")
st.write("Explore your Neo4j graph data using Cypher queries.")

# --- Query Input ---
cypher_query = st.text_area("Enter your Cypher Query", "MATCH (n) RETURN n LIMIT 10")

# --- Neo4j Connection Credentials ---
# For production, replace these with st.secrets["NEO4J_URI"] style
uri = st.secrets["NEO4J_URI"]
user = st.secrets["NEO4J_USER"]
password = st.secrets["NEO4J_PASSWORD"]

# --- Neo4j Driver Setup ---
driver = GraphDatabase.driver(uri, auth=(user, password))

# --- Run Query Function ---
def run_cypher_query(tx, query):
    result = tx.run(query)
    return [record.data() for record in result]

# --- Run Query on Button Click ---
if st.button("Run Query"):
    if not cypher_query.strip():
        st.warning("Please enter a Cypher query.")
    else:
        try:
            with driver.session() as session:
                results = session.read_transaction(run_cypher_query, cypher_query)
                st.success("Query executed successfully!")
                st.json(results)
        except Exception as e:
            st.error(f"Error running query: {e}")
