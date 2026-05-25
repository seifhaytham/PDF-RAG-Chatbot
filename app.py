import gradio as gr
from embedder import embed_and_store
from pdf_processor import extract_text, chunk_text
from chat import chat

def process_pdfs(pdf_files):
    if not pdf_files:
        return "No files uploaded."
    
    for pdf_file in pdf_files:
        text = extract_text(pdf_file.name)
        chunks = chunk_text(text)
        embed_and_store(chunks, source=pdf_file.name)
    
    return f"Processed {len(pdf_files)} PDF(s) successfully. You can now ask questions."

def answer_question(question):
    return chat(question)

with gr.Blocks() as app:
    gr.Markdown("# Chat with your PDFs")
    
    with gr.Row():
        pdf_input = gr.File(label="Upload your PDFs", file_count="multiple")
        process_btn = gr.Button("Process PDFs")
    
    status = gr.Textbox(label="Status")
    process_btn.click(fn=process_pdfs, inputs=pdf_input, outputs=status)
    
    with gr.Row():
        question_input = gr.Textbox(label="Ask a question")
        ask_btn = gr.Button("Ask")
    
    answer_output = gr.Textbox(label="Answer")
    ask_btn.click(fn=answer_question, inputs=question_input, outputs=answer_output)

if __name__ == "__main__":
    app.launch()