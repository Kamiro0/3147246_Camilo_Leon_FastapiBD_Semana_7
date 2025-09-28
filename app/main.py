from fastapi import FastAPI, HTTPException, Request, Depends
from pydantic import BaseModel
from datetime import datetime
from sqlalchemy.orm import Session
from app import database, models
from app.rate_limit import RateLimitMiddleware
from app.monitoring import REQUEST_COUNT, REQUEST_LATENCY, metrics_response

# Crear tablas en la BD
models.Base.metadata.create_all(bind=database.engine)

# Inicializar FastAPI
app = FastAPI(title='Floristería - Reservas y Equipamiento (flower_)')

# Middleware de rate limiting
app.add_middleware(RateLimitMiddleware)

# Esquema de entrada para reservas
class ReservationIn(BaseModel):
    client_name: str
    equipment_id: int
    quantity: int
    time_slot: datetime

# Dependencia para obtener sesión de la base de datos
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------------------
# Endpoints
# ---------------------------

@app.get('/equipment', tags=['equipment'])
async def list_equipment(db: Session = Depends(get_db)):
    items = db.query(models.Equipment).all()
    return [
        {"id": i.id, "name": i.name, "quantity": i.quantity}
        for i in items
    ]

@app.post('/reservations', tags=['reservations'])
async def create_reservation(reservation: ReservationIn, request: Request, db: Session = Depends(get_db)):
    REQUEST_COUNT.labels(method=request.method, endpoint=request.url.path).inc()
    with REQUEST_LATENCY.labels(endpoint=request.url.path).time():
        equip = db.query(models.Equipment).filter(models.Equipment.id == reservation.equipment_id).first()
        if not equip:
            raise HTTPException(status_code=404, detail='Equipment not found')

        reserved = db.query(models.Reservation).filter(
            models.Reservation.equipment_id == reservation.equipment_id,
            models.Reservation.time_slot == reservation.time_slot
        ).with_entities(models.Reservation.quantity).all()

        reserved_qty = sum([r[0] for r in reserved]) if reserved else 0

        if reserved_qty + reservation.quantity > equip.quantity:
            raise HTTPException(status_code=400, detail='Not enough equipment available')

        rec = models.Reservation(
            client_name=reservation.client_name,
            equipment_id=reservation.equipment_id,
            quantity=reservation.quantity,
            time_slot=reservation.time_slot
        )
        db.add(rec)
        db.commit()
        db.refresh(rec)

        return {
            "id": rec.id,
            "client_name": rec.client_name,
            "equipment_id": rec.equipment_id,
            "quantity": rec.quantity,
            "time_slot": rec.time_slot.isoformat()
        }

@app.get('/reservations', tags=['reservations'])
async def list_reservations(db: Session = Depends(get_db)):
    items = db.query(models.Reservation).all()
    return [
        {
            "id": i.id,
            "client_name": i.client_name,
            "equipment_id": i.equipment_id,
            "quantity": i.quantity,
            "time_slot": i.time_slot.isoformat()
        }
        for i in items
    ]

@app.get('/metrics')
async def metrics():
    return metrics_response()

@app.get('/health')
async def health():
    return {"status": "ok"}
