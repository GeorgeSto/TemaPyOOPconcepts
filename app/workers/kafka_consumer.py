from time import time
from kafka import KafkaConsumer
import json
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
from app.services.compute import calculate_math
from app.database import SessionLocal
from app.models.db_model import MathRequest
from concurrent.futures import ThreadPoolExecutor
from app.services.executor import run_in_thread
import threading
import time



def process_message(data):
    operation = data["operation"]
    number = data["number"]
    exponent = data.get("exponent")

    # calculez rezultatul operatiei
    try:
        result = calculate_math(operation, number, exponent)
    except Exception as e:
        print(f"Error: {e}")
        return

    # se salveaza in bd
    input_str = f"{number},{exponent}" if exponent is not None else str(number)

    db = SessionLocal()
    db.add(MathRequest(operation=operation, input=input_str, result=str(result)))
    db.commit()
    db.close()

    # verificare daca se proceseaza pe thread-uri separate
    print(f"Processed: {operation}({input_str}) = {result}")
    
    print(f"Start {operation} on thread: {threading.current_thread().name}")
    time.sleep(3) 
    print(f"Done {operation} on thread: {threading.current_thread().name}")


consumer = KafkaConsumer(
    'math-operations',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest', # se citesc toate mesajele si cele mai vechi
    enable_auto_commit=True,
    group_id='math-group',
    value_deserializer=lambda m: json.loads(m.decode('utf-8')) # se decodifica mesajul din bytes in JSON
)

print("Kafka consumer started. Listening for messages...")

# verific daca consumer Kafka este activ si actualizez timestamp
def update_heartbeat():
    with open(".consumer_heartbeat", "w") as f:
        f.write(str(time.time()))


for message in consumer:
    update_heartbeat()
    run_in_thread(process_message, message.value)