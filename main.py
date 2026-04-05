from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Finance API running successfully"}

from database import Base, engine
import models.transaction

Base.metadata.create_all(bind=engine)

from routes import transaction_routes

app.include_router(transaction_routes.router)