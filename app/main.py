from fastapi import FastAPI

from app.api.routes.chat import router as chat_router
from app.api.routes.customers import router as customer_router
from app.api.routes.orders import router as order_router
from app.api.routes.products import (router as product_router)

app = FastAPI(title="AI Customer Support",
              description="AI powered customer support system using Langgraph",
              version="1.0.0")

app.include_router(chat_router)
app.include_router(customer_router)
app.include_router(order_router)
app.include_router(product_router)




@app.get("/health")
def health_check():

    return {
        "status" : "success",
        "message" : "AI Agent is running"
    }