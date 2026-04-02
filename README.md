# Resume Chat

An intelligent resume analysis app built with Streamlit and LangChain. Upload a PDF resume and ask questions about the candidate's experience, skills, and qualifications using Claude AI.

## Features

- 📄 PDF resume upload and processing
- 🤖 AI-powered Q&A using Claude Haiku
- 🔍 Semantic search with HuggingFace embeddings
- 💾 Session-based conversation memory
- 🔒 Privacy-focused with automatic cleanup

## Tech Stack

- **Frontend**: Streamlit
- **LLM**: Claude (Anthropic)
- **Embeddings**: HuggingFace (all-MiniLM-L6-v2)
- **Vector DB**: Chroma
- **Framework**: LangChain

## Setup

1. Clone the repository:
```bash
git clone https://github.com/mhamdiamiin/resume-chat.git
cd resume-chat
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Get your Anthropic API key from [console.anthropic.com](https://console.anthropic.com/)

5. Run the app:
```bash
streamlit run app.py
```

## Usage

1. Enter your Anthropic API key in the sidebar
2. Upload a PDF resume
3. Wait for the resume to be processed
4. Ask questions about the candidate's experience

Example questions:
- "What is this candidate's experience with Python?"
- "Does the candidate have management experience?"
- "What are the key skills listed?"

## Environment Variables

You can set your API key as an environment variable instead of entering it each time:
```bash
export ANTHROPIC_API_KEY=your_api_key_here
```

## Privacy

- PDFs are processed locally and deleted immediately after processing
- Vector embeddings are stored in memory only
- No resume data is logged or stored persistently
