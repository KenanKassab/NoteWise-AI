import gradio as gr
import requests

def query_api(question):
    # Replace with your local API endpoint
    response = requests.post("http://localhost:8000/query", json={"question": question})
    return response.json()["answer"]

with gr.Blocks(title="NoteWise AI") as demo:
    gr.Markdown("# 🧠 NoteWise AI Assistant")
    gr.Markdown("Ask anything about your knowledge base")
    
    with gr.Row():
        input_box = gr.Textbox(label="Your Question", placeholder="What did I learn about RAG?")
        output_box = gr.Textbox(label="Answer", interactive=False)
    
    submit_btn = gr.Button("Ask AI")
    submit_btn.click(query_api, inputs=input_box, outputs=output_box)

demo.launch()