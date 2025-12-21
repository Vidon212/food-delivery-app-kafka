import uuid
from confluent_kafka import Producer
import json

producer_config = {
    "bootstrap.servers": "localhost:9092",
}

producer = Producer(producer_config)

order = {
    "order_id": str(uuid.uuid4()),
    "user": "vidon",
    "item": "biscuits",
    "quantity": 5
}

def delivery_report(err, msg):
    if err is not None:
        print(f"Message delivery failed: {err}")
    else:
        print(f"Message delivered to {msg.topic()} [{msg.partition()}] at offset {msg.offset()}")
        print(f"Message: {msg.value().decode('utf-8')}")


value = json.dumps(order).encode("utf-8")

producer.produce(topic="orders", value=value, callback=delivery_report)

producer.flush()
