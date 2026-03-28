from fastapi import FastAPI, HTTPException
from database import Base, engine, SessionLocal
from models.customer import Customer
from services.ingestion import ingest_data
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)


@app.post("/api/ingest")
def ingest():
    count = ingest_data()
    return {"status": "success", "records_processed": count}


@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10):
    db = SessionLocal()
    offset = (page - 1) * limit

    data = db.query(Customer).offset(offset).limit(limit).all()

    return data


@app.get("/api/customers/{id}")
def get_customer(id: str):
    db = SessionLocal()
    obj = db.query(Customer).filter_by(customer_id=id).first()

    if not obj:
        raise HTTPException(status_code=404, detail="Not found")

    return obj