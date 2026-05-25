import json
from google import genai
from chat import chat
from embedder import embed_and_store
from pdf_processor import extract_text, chunk_text
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

def load_test_set(path: str) -> list[dict]:
    with open(path, "r") as f:
        return json.load(f)

def judge_answer(question: str, expected: str, actual: str) -> bool:
    prompt = f"""You are evaluating a question answering system.

Question: {question}
Expected answer: {expected}
Actual answer: {actual}

Does the actual answer correctly answer the question with the same meaning as the expected answer?
Reply with only YES or NO."""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text.strip().upper() == "YES"

def evaluate(test_set_path: str, pdf_path: str):
    text = extract_text(pdf_path)
    chunks = chunk_text(text)
    embed_and_store(chunks, source=pdf_path)

    test_set = load_test_set(test_set_path)
    correct = 0

    for item in test_set:
        question = item["question"]
        expected = item["answer"]
        actual = chat(question)
        is_correct = judge_answer(question, expected, actual)

        print(f"Question: {question}")
        print(f"Expected: {expected}")
        print(f"Actual:   {actual}")
        print(f"Result:   {'✓' if is_correct else '✗'}")
        print("-" * 50)

        if is_correct:
            correct += 1

    accuracy = (correct / len(test_set)) * 100
    print(f"\nFinal Score: {correct}/{len(test_set)} ({accuracy:.1f}%)")
