import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate


load_dotenv()

DB_DIR = "db/chroma_db"


class RAGAssistant:

    def __init__(self):

        self.embeddings = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5"
        )

        self.vectordb = Chroma(
            persist_directory=DB_DIR,
            embedding_function=self.embeddings
        )

        self.retriever = self.vectordb.as_retriever(
            search_kwargs={"k": 4}
        )

        self.llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0
        )

        self.prompt = ChatPromptTemplate.from_template(
            """
You are a helpful AI assistant.

Use only the provided context.

If the answer cannot be found,
say "I don't know."

Chat History:
{history}

Context:
{context}

Question:
{question}
"""
        )

    def ask(self, question, history):

        docs = self.retriever.invoke(question)

        context = "\n\n".join(
            doc.page_content
            for doc in docs
        )

        history_text = ""

        for q, a in history:
            history_text += f"User: {q}\n"
            history_text += f"Assistant: {a}\n"

        prompt = self.prompt.format(
            history=history_text,
            context=context,
            question=question
        )

        response = self.llm.invoke(prompt)

        return {
            "answer": response.content,
            "sources": docs
        }