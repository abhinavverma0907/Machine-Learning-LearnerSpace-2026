import streamlit as st
from vector_store import VectorStore
from llm import generate_answer
from config import TOP_K

# Page setup
st.set_page_config(page_title="IITB Insti-Assist", page_icon="🎓")

@st.cache_resource
def load_store():
    store = VectorStore()
    store.load()
    return store

# Header
st.title("IITB Insti-Assist")
st.write("A minimal RAG-powered chatbot. Ask questions grounded in your uploaded documents.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and "sources" in msg:
            st.caption(f"Sources: {', '.join(msg['sources'])}")

# Chat Input
query = st.chat_input("Ask a question...")

if query:
    # Display user query
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    # Generate and display response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                store = load_store()
                retrieved = store.search(query, top_k=TOP_K)
                result = generate_answer(query, retrieved)

                # Show answer
                st.markdown(result["answer"])
                
                # Show sources using simple caption
                sources_str = ", ".join(result["sources"])
                st.caption(f"Sources: {sources_str}")

                # Save response to history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "sources": result["sources"],
                })

            except FileNotFoundError:
                st.error("Vector index not found. Please run `python build_index.py` first.")
            except Exception as e:
                st.error(f"Error: {e}")
