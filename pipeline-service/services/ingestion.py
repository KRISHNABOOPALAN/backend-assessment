import requests
from database import SessionLocal
from models.customer import Customer

def ingest_data():
    db = SessionLocal()

    page = 1
    total = 1
    processed = 0

    while True:
        res = requests.get(f"http://mock-server:5000/api/customers?page={page}&limit=10")
        data = res.json()

        for c in data["data"]:
            obj = db.query(Customer).filter_by(customer_id=c["customer_id"]).first()

            if obj:
                for key, value in c.items():
                    setattr(obj, key, value)
            else:
                obj = Customer(**c)
                db.add(obj)

            processed += 1

        db.commit()

        if page * 10 >= data["total"]:
            break

        page += 1

    return processed