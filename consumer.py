from confluent_kafka import Consumer
import json

consumer_config = {
    "bootstrap.servers": "localhost:9092",
    "group.id": "orders-group",
    "auto.offset.reset": "earliest"
}

consumer = Consumer(consumer_config)

consumer.subscribe(["orders"])

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            print(f"Error: {msg.error()}")
            continue
        print(f"Message: {msg.value().decode('utf-8')}")
        order = json.loads(msg.value().decode('utf-8'))
        print(f"Received order: {order['quantity']} x {order['item']} for {order['user']}")    
except KeyboardInterrupt:
    print("\nBye")
finally:
    consumer.close()