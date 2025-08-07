from fastapi import APIRouter
from app.services.health import (
    check_kafka_broker,
    check_kafka_consumer,
    check_sqlite
)

monitoring_router = APIRouter()
# aici se verifica health 
@monitoring_router.get("/health")
def health_check():
    return {
        "fastapi": "ok",
        "kafka_broker": check_kafka_broker(),
        "kafka_consumer": check_kafka_consumer(),
        "sqlite_db": check_sqlite(),
        "operations": {
            "pow": "ready",
            "fibonacci": "ready",
            "factorial": "ready"
        }
    }
