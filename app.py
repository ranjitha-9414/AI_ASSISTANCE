import streamlit as st
from chromadb import PersistentClient
from langchain_community.embeddings import SentenceTransformerEmbeddings

st.set_page_config(page_title="HR Assistant", layout="wide")
st.title("🤖 HR Assistant")
st.write("Search HR policies in real-time using AI!")

# initialize DB + Embeddings
client = PersistentClient(path="vectorstore")
collection = client.get_or_create_collection("hr_docs")
embedder = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

# Session state to handle real-time updates
if "query" not in st.session_state:
    st.session_state.query = ""

def update_query():
    st.session_state.query = st.session_state.input

st.text_input(
    "Enter your HR question:",
    key="input",
    on_change=update_query,
    placeholder="Start typing... (e.g., benefits, leave, bonus)",
)

query = st.session_state.query


def filter_best_lines(context, query):
    lines = context.split("\n")
    query_lower = query.lower()

    matched = []
    for i, line in enumerate(lines):
        if query_lower in line.lower():
            matched.append(line)

            # get bullet points below it
            j = i + 1
            while j < len(lines) and lines[j].strip().startswith("-"):
                matched.append(lines[j])
                j += 1

    return "\n".join(matched) if matched else context


if query.strip() != "":
    # Generate embedding
    query_emb = embedder.embed_query(query)

    # Search DB
    results = collection.query(query_embeddings=[query_emb], n_results=3)

    # Combine results
    context = "\n\n".join(results["documents"][0])

    # Filter relevant lines
    clean = filter_best_lines(context, query)

    st.markdown("### 📝 Best Answer Found:")
    st.success(clean)
