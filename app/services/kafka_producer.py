from kafka import KafkaProducer
import json

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8') # transforma obiectul Py in string JSON si face encode in bytes 
)

# trimit date catre kafka
def send_to_kafka(operation: str, number: int, exponent: int = None):
    payload = {
        "operation": operation,
        "number": number,
        "exponent": exponent
    }
    producer.send("math-operations", value=payload)
    producer.flush()
