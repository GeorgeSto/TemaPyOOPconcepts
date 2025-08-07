from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.request_model import MathRequestModel
from app.models.db_model import MathRequest
from app.services.compute import calculate_math
from app.database import get_db
from app.services.kafka_producer import send_to_kafka
from fastapi import APIRouter, Form
from app.security.auth import create_access_token
from datetime import timedelta
from app.security.auth import authorize

router = APIRouter()

@router.post("/calculate")
def calculate(req: MathRequestModel, db: Session = Depends(get_db), _: str = Depends(authorize)):
    # aici transform inputul in string folosit pentru salvare / comparatie
    input_value = f"{req.number},{req.exponent}" if req.exponent is not None else str(req.number)

    # se cauta daca exista in istoric
    existing = (
        db.query(MathRequest)
        .filter_by(operation=req.operation, input=input_value)
        .first()
    )
    if existing:
        return {
            "result": int(existing.result),
            "cached": True
        }

    # se calculeaza daca nu exista in istoric
    try:
        result = calculate_math(req.operation, req.number, exponent=req.exponent)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # se salveaza in bd
    db_request = MathRequest(
        operation=req.operation,
        input=input_value,
        result=str(result)
    )
    db.add(db_request)
    db.commit()

    return {
        "result": result,
        "cached": False
    }

# trimit datele catre kafka
@router.post("/enqueue")
def enqueue(req: MathRequestModel, _: str = Depends(authorize)):
    send_to_kafka(req.operation, req.number, req.exponent)
    return {"message": "Operation added to Kafka queue"}


auth_router = APIRouter()

@auth_router.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    if username == "user" and password == "password":  #aici am pus eu numele si parola pentru a putea avea acces la token, se poate pune orice
        access_token = create_access_token(data={"sub": username})
        return {"access_token": access_token, "token_type": "bearer"}
    raise HTTPException(status_code=400, detail="Incorrect username or password")