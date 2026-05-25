from dotenv import load_dotenv
from google import genai
from retriever import retrieve
from embedder import embed_and_store
from pdf_processor import extract_text, chunk_text

# Load environment variables from .env
load_dotenv()

# Initialize the modern Gemini client (automatically loads GEMINI_API_KEY from environment)
client = genai.Client()

conversation_history = []

def chat(question: str) -> str:
    relevant_chunks = retrieve(question)
    if not relevant_chunks:
        return "I don't have enough information in the uploaded documents to answer this question."

    context = "\n\n".join(relevant_chunks)

    conversation_history.append({
        "role": "user",
        "parts": [question]
    })

    prompt = f"""Answer the question based only on the context below.
    
Context:
{context}

Conversation so far:
{format_history()}

Question: {question}"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    answer = response.text
    conversation_history.append({
        "role": "model",
        "parts": [answer]
    })

    return answer

def format_history() -> str:
    history_text = ""
    for message in conversation_history[:-1]:
        role = "User" if message["role"] == "user" else "Assistant"
        history_text += f"{role}: {message['parts'][0]}\n"
    return history_text