from fastapi import FastAPI, HTTPException, status
from sqlalchemy import Column, Integer, String
from database import Base, engine, SessionLocal

app = FastAPI()

class OrderModel(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    customer_name = Column(String(100))
    total_price = Column(Integer)
Base.metadata.create_all(bind=engine)

@app.get("/orders/{order_id}")
def get_order_detail(order_id: int):
    db = SessionLocal()
    try:
        order = db.query(OrderModel).filter(OrderModel.id == order_id).first()
        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found"
            )
        return {
            "id": order.id,
            "customer": order.customer_name,
            "total_price": order.total_price
        }
    finally:
        db.close()