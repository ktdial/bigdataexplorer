import streamlit as st
import pandas as pd

st.set_page_config(page_title="Big Data Explorer", layout="wide")

# Sidebar navigation
st.sidebar.title("Navigation")
section = st.sidebar.radio("Go to", ["Home", "Graph Database", "Apache Spark"])

# Home Page
if section == "Home":
    st.title("🧠 Big Data Explorer")
    st.markdown("Welcome to the Big Data Explorer UI! Select a tool from the sidebar to begin.")

# Graph DB Section (e.g., Neo4j tasks)
elif section == "Graph Database":
    st.title("🧩 Graph Database Explorer (Neo4j)")

    st.info("Enter Cypher queries below to interact with Neo4j.")
    cypher_query = st.text_area("Cypher Query")

    if st.button("Run Query"):
        st.warning("This is a placeholder. Add Neo4j driver code to run the query.")
        # Example: with driver.session() as session: ...

# Spark Section (simplified to Pandas for demo)
elif section == "Apache Spark":
    st.title("⚡ Apache Spark Simulator")

    uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        st.subheader("📊 Data Preview")
        st.dataframe(df.head())

        st.subheader("📈 Quick Summary")
        st.write(df.describe())

        if st.button("Show Age < 40 (if 'age' column exists)"):
            if 'age' in df.columns:
                st.write(df[df['age'] < 40])
            else:
                st.error("No 'age' column found.")

# Footer
st.markdown("---")
st.caption("Created for MSDS 555 - Big Data Management")
