# 💰 Financial AI Chatbot

A RAG-powered financial chatbot built with LangChain, Groq LLM, FAISS vector store, and Tavily web search.

## Features
- 🤖 LLM-powered chat using Groq (Llama3)
- 📄 RAG — Upload PDF and ask questions about it
- 🌐 Live web search using Tavily
- ⚡ Concise / Detailed response modes

## Setup

1. Add your API keys in `config/config.py`
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the app:
   ```
   python -m streamlit run app.py
   ```

## Project Structure
```
NeoStats_Financial_Chatbot/
├── config/
│   └── config.py        ← API keys & settings
├── models/
│   ├── llm.py           ← Groq LLM setup
│   └── embeddings.py    ← HuggingFace embeddings
├── utils/
│   ├── rag_utils.py     ← PDF processing & retrieval
│   └── search_utils.py  ← Tavily web search
├── app.py               ← Main Streamlit app
└── requirements.txt
```
