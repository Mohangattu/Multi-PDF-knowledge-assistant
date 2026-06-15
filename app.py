import streamlit as st

from rag import RAGAssistant


st.set_page_config(
    page_title="Multi PDF Knowledge Assistant",
    layout="wide"
)

st.title("📚 Multi-PDF Knowledge Assistant")


if "assistant" not in st.session_state:
    st.session_state.assistant = RAGAssistant()

if "history" not in st.session_state:
    st.session_state.history = []


query = st.chat_input(
    "Ask a question..."
)

if query:

    result = st.session_state.assistant.ask(
        query,
        st.session_state.history
    )

    answer = result["answer"]

    st.session_state.history.append(
        (query, answer)
    )


for q, a in st.session_state.history:

    with st.chat_message("user"):
        st.write(q)

    with st.chat_message("assistant"):
        st.write(a)


if query:

    st.divider()

    st.subheader("Sources")

    shown = set()

    for doc in result["sources"]:

        source = doc.metadata.get(
            "source",
            "Unknown"
        )

        page = doc.metadata.get(
            "page",
            "N/A"
        )

        citation = f"{source} (Page {page})"

        if citation not in shown:
            shown.add(citation)
            st.write("•", citation)