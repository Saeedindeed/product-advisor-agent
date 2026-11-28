from database import Base, engine
from models import ChatMessage
from fastapi import FastAPI
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
from database import SessionLocal
from main import graph


app = FastAPI()
Base.metadata.create_all(bind=engine)

class ChatRequest(BaseModel):
    message: str
    thread_id: str


@app.post("/chat")
def chat(request: ChatRequest):
    result = graph.invoke(
        {"messages": [HumanMessage(content=request.message)]},
        config={"configurable": {"thread_id": request.thread_id}}
    )

    answer_content = result["messages"][-1].content

    if isinstance(answer_content, str):
        answer = answer_content
    else:
        answer = "\n".join(
            block["text"]
            for block in answer_content
            if isinstance(block, dict) and block.get("type") == "text"
        )
    db = SessionLocal()
    try:
        message_record = ChatMessage(
            thread_id=request.thread_id,
            user_message=request.message,
            assistant_answer=answer
        )
        db.add(message_record)
        db.commit()
    finally:
        db.close()
    return {"answer": answer}
    