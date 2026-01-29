import streamlit as st

from crawler import crawl_website
from embeddings import create_vector_db, load_vector_db
from qa import answer_question
from memory import init_memory, add_to_memory


st.set_page_config(page_title="Website Chatbot", layout="centered")
st.title("Website-Based AI Chatbot")


# -------- Session State --------
if "db_ready" not in st.session_state:
    st.session_state.db_ready = False

if "vector_db" not in st.session_state:
    st.session_state.vector_db = None

if "chat_memory" not in st.session_state:
    st.session_state.chat_memory = init_memory()


# -------- URL Input --------
url = st.text_input("Enter Website URL")


if st.button("Index Website"):
    if not url:
        st.error("Please enter a valid URL.")
    else:
        with st.spinner("Crawling and indexing website..."):
            chunks = crawl_website(url)

            if not chunks:
                st.error("Failed to extract content from the website.")
            else:
                create_vector_db(chunks)
                st.session_state.vector_db = load_vector_db()
                st.session_state.db_ready = True
                st.success("Website indexed successfully!")


# -------- Question Answering --------
if st.session_state.db_ready:
    st.subheader("Ask Questions")

    question = st.text_input("Your question")

    if question:
        answer = answer_question(question, st.session_state.vector_db)

        st.session_state.chat_memory = add_to_memory(
            st.session_state.chat_memory, question, answer
        )

        st.markdown("**Answer:**")
        st.write(answer)

        st.subheader("Conversation History")
        for item in st.session_state.chat_memory:
            st.markdown(f"**Q:** {item['question']}")
            st.markdown(f"**A:** {item['answer']}")
    else:
        st.warning("Please enter a question.")
