from kafka import KafkaProducer
from kafka.errors import KafkaError
import os
from app.database import SessionLocal
from sqlalchemy import text
import time

def check_kafka_broker():
    try:
        producer = KafkaProducer(bootstrap_servers="localhost:9092")
        producer.close()
        return True
    except KafkaError:
        return False

# verifica daca consumatorul Kafka este pornit verificand daca timestamp-ul a fost actualizat recent
def check_kafka_consumer():
    try:
        with open(".consumer_heartbeat", "r") as f:
            last_update = float(f.read())
        # Daca a fost actualizat în ultimele 30 secunde, se considera ca e activ
        return (time.time() - last_update) < 30
    except Exception:
        return False

def check_sqlite():
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        db.close()
        return True
    except Exception as e:
        print("SQLite error:", e)
        return False

