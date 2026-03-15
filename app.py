import sys
import os
sys.path.insert(0, os.path.abspath(
    os.path.join(os.path.dirname(__file__))))

import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from models.llm import get_chatgroq_model
from utils.rag_utils import process_document, get_relevant_chunks
from utils.search_utils import search_web
from config.config import CONCISE_PROMPT, DETAILED_PROMPT

st.set_page_config(
    page_title="Financial AI Chatbot",
    page_icon="💰",
    layout="wide"
)

def get_chat_response(chat_model, messages, system_prompt):
    try:
        formatted = [SystemMessage(content=system_prompt)]
        for msg in messages:
            if msg["role"] == "user":
                formatted.append(HumanMessage(content=msg["content"]))
            else:
                formatted.append(AIMessage(content=msg["content"]))
        response = chat_model.invoke(formatted)
        return response.content
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    st.title("💰 Financial AI Chatbot")
    st.markdown("Ask anything about Indian markets, companies and financial data!")

    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "vectorstore" not in st.session_state:
        st.session_state.vectorstore = None

    with st.sidebar:
        st.title("⚙️ Settings")
        st.subheader("Response Mode")
        mode = st.radio("Choose mode:", ["Concise", "Detailed"], index=0)
        st.divider()
        st.subheader("📄 Upload Document")
        st.markdown("Upload a PDF to chat with it!")
        uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
        if uploaded_file:
            if st.button("Process Document", use_container_width=True):
                with st.spinner("Processing document..."):
                    try:
                        st.session_state.vectorstore = process_document(uploaded_file)
                        st.success("Document ready!")
                    except Exception as e:
                        st.error(f"Error: {e}")
        st.divider()
        st.subheader("🌐 Web Search")
        use_web = st.toggle("Enable live web search", value=False)
        st.divider()
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.vectorstore = None
            st.rerun()

    try:
        chat_model = get_chatgroq_model()
    except Exception as e:
        st.error(f"Model error: {str(e)}")
        return

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask about Indian companies, markets or upload a document..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        system_prompt = CONCISE_PROMPT if mode == "Concise" else DETAILED_PROMPT

        if st.session_state.vectorstore:
            try:
                context = get_relevant_chunks(st.session_state.vectorstore, prompt)
                system_prompt += f"\n\nUse this context to answer:\n{context}"
            except Exception as e:
                st.warning(f"RAG retrieval issue: {e}")

        if use_web:
            with st.spinner("Searching web..."):
                web_results = search_web(prompt)
                system_prompt += f"\n\nWeb search results:\n{web_results}"

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = get_chat_response(chat_model, st.session_state.messages, system_prompt)
                st.markdown(response)

        st.session_state.messages.append({"role": "assistant", "content": response})

if __name__ == "__main__":
    main()
