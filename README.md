# NoteWise AI - Personal RAG Assistant

A personal AI assistant that learns from your notes, documents, and knowledge base to answer questions automatically. Powered by RAG (Retrieval-Augmented Generation) and automated with n8n.

## ✨ Features
- Query your personal documents with natural language
- Real-time integration with Notion/Gmail via n8n
- Self-updating knowledge base
- Deployable API and web UI

## 🛠️ Tech Stack
- **Backend**: FastAPI, LangChain, ChromaDB
- **Frontend**: Gradio
- **Automation**: n8n
- **Embeddings**: Sentence Transformers (`all-MiniLM-L6-v2`)
- **Deployment**: Render.com

## 🚀 Quick Start
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Set up environment variables
4. Run: `python backend/main.py`
5. Visit `http://localhost:8000`

## 📁 Project Structure
See `STRUCTURE.md` for detailed breakdown.

## 📚 Usage
- API endpoint: `/query` (POST with `{"question": "..."}`)
- Web UI: `/` (Gradio interface)

## 🤝 Contributing
Pull requests welcome!

## 📄 License
MIT