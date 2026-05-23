import streamlit as st
from search_engine import (
    load_sample_data,
    add_document,
    semantic_search,
    answer_with_context,
    collection
)

st.set_page_config(page_title="Semantic Search", page_icon="🔍")
st.title("🔍 Semantic Search Engine")
st.caption("Search by meaning, not just keywords")

# load sample data once
if "data_loaded" not in st.session_state:
    loaded = load_sample_data()
    st.session_state.data_loaded = True
    if loaded:
        st.success("✅ Sample knowledge base loaded!")

# sidebar — add documents
with st.sidebar:
    st.header("➕ Add Document")
    new_doc = st.text_area("Enter text to add:", height=100)
    if st.button("Add to Knowledge Base"):
        if new_doc.strip():
            add_document(new_doc.strip())
            st.success("✅ Document added!")
        else:
            st.warning("Please enter some text first.")

    st.divider()
    st.metric("Documents in DB", collection.count())
    st.caption("Day 11 — 30 Day AI Bootcamp")

# tabs — search and browse
tab1, tab2 = st.tabs(["🔍 Search", "💬 Ask AI"])

with tab1:
    st.subheader("Semantic Search")
    query = st.text_input("Search your knowledge base...")

    if query:
        results = semantic_search(query, top_k=3)
        if results:
            st.markdown("**Top Results:**")
            for i, (doc, distance) in enumerate(results):
                similarity = round((1 - distance) * 100, 1)
                with st.expander(f"Result {i+1} — {similarity}% match"):
                    st.write(doc)
        else:
            st.info("No results found.")

with tab2:
    st.subheader("Ask AI")
    st.caption("AI answers using only your knowledge base")
    question = st.text_input("Ask a question...")

    if question:
        with st.spinner("Searching + thinking..."):
            results = semantic_search(question, top_k=3)
            answer = answer_with_context(question, results)

        st.markdown("**Answer:**")
        st.write(answer)

        if results:
            st.markdown("**Sources used:**")
            for doc, distance in results:
                similarity = round((1 - distance) * 100, 1)
                st.caption(f"📌 {similarity}% — {doc[:80]}...")