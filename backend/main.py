from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag_core import query_rag  # Your RAG function

app = FastAPI(title="NoteWise AI API")

class QueryRequest(BaseModel):
    question: str

@app.get("/")
def read_root():
    return {"message": "Welcome to NoteWise AI API"}

@app.post("/query")
def get_answer(request: QueryRequest):
    try:
        answer = query_rag(request.question)
        return {"question": request.question, "answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)