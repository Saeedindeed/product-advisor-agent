import re
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from langchain_core.messages import HumanMessage
from pydantic import BaseModel

from database import Base, SessionLocal, engine
from main import graph
from models import ChatMessage
from tools import load_products


app = FastAPI()
Base.metadata.create_all(bind=engine)

HOME_PAGE = Path(__file__).resolve().parent / "web" / "index.html"
PRODUCT_REFERENCE = re.compile(r"[ \t]*\[\[product:([A-Za-z0-9_.-]+)\]\]")
PRODUCT_CARD_FIELDS = (
    "product_id", "product_name", "brand", "price_aed", "size", "product_url",
)


class ChatRequest(BaseModel):
    message: str
    thread_id: str
    include_products: bool = False


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(HOME_PAGE, media_type="text/html")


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
    product_ids = dict.fromkeys(PRODUCT_REFERENCE.findall(answer))
    answer = PRODUCT_REFERENCE.sub("", answer).strip()
    response = {"answer": answer}

    if request.include_products:
        response["products"] = []
        if product_ids:
            catalog = {product["product_id"]: product for product in load_products()}
            response["products"] = [
                {field: catalog[product_id][field] for field in PRODUCT_CARD_FIELDS}
                for product_id in product_ids
                if product_id in catalog
            ]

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
    return response
