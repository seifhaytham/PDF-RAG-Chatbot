# PDF RAG Chatbot

> **A Telegram bot powered by Retrieval Augmented Generation (RAG) for intelligent PDF document interaction**

## Overview

PDF RAG Chatbot is an advanced document interaction system that enables users to have natural conversations with their PDF documents. Leveraging Retrieval Augmented Generation (RAG) technology, the bot retrieves relevant document sections and generates accurate, contextually grounded responses without hallucination.

## Key Features

- 📤 **PDF Upload** - Seamlessly upload PDF documents via Telegram
- 💬 **Natural Language Queries** - Ask questions in plain English
- 🎯 **Accurate Answers** - Responses grounded exclusively in document content
- 🧠 **Conversation Memory** - Maintains context across multiple questions
- 🔍 **Hybrid Search** - Combines semantic and keyword-based retrieval
- ⭐ **Intelligent Reranking** - Cross-encoder powered result optimization

## Technology Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python |
| **Embeddings** | sentence-transformers (all-MiniLM-L6-v2) |
| **Vector Database** | ChromaDB |
| **Keyword Search** | BM25 |
| **Reranking** | Cross-encoder (ms-marco-MiniLM) |
| **LLM** | Google Gemini 2.5 Flash |
| **Telegram Integration** | python-telegram-bot |

## Prerequisites

- Python 3.8 or higher
- Telegram Bot Token ([get one here](https://t.me/botfather))
- Google Gemini API Key ([get one here](https://aistudio.google.com/app/apikey))

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd PDF-RAG-Chatbot
```

### 2. Create Virtual Environment

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_gemini_api_key_here
BOT_TOKEN=your_telegram_bot_token_here
```

## Usage

### Telegram Bot

Start the bot with:

```bash
python bot.py
```

Then interact with your bot on Telegram:
1. Send `/start` to initialize
2. Upload a PDF file
3. Ask questions about the document



## Project Structure

```
.
├── bot.py              # Telegram bot entry point
├── chat.py             # LLM interaction and conversation logic
├── embedder.py         # PDF embedding and storage
├── retriever.py        # Hybrid search and reranking
├── pdf_processor.py    # PDF text extraction and chunking
├── storage.py          # In-memory chunk storage
├── evaluate.py         # Evaluation framework with test sets
├── requirements.txt    # Python dependencies
├── .env                # Environment variables (local only)
└── ReadMe.md           # This file
```

## Architecture

```
PDF Upload → Text Extraction → Chunking → Embedding + Storage
                                              ↓
                                    Semantic + Keyword Search
                                              ↓
                                         Reranking
                                              ↓
                                      Context Prompt
                                              ↓
                                      Gemini LLM
                                              ↓
                                     User Response
```

## Configuration

### Chunking Parameters
Edit `pdf_processor.py` to adjust:
- `chunk_size`: Number of sentences per chunk (default: 10)
- `overlap`: Sentence overlap between chunks (default: 1)

### Retrieval Parameters
Edit `retriever.py` to tune:
- `DISTANCE_THRESHOLD`: Vector similarity threshold
- `RERANK_TOP_N`: Number of documents to rerank (default: 10)
- `FINAL_TOP_N`: Final context chunks to use (default: 3)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For issues and questions, please open an issue on GitHub.