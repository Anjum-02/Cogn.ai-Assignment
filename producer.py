from confluent_kafka import Producer
import time

conf = {'bootstrap.servers': 'localhost:9092'}
producer = Producer(conf)

print("🚀 Producer started… Sending messages")

messages = [
    "Message 0 from Ram",
    "Message 1 from Sita",
    "Message 2 from John",
    "Message 3 from Ali",
]

for msg in messages:
    producer.produce("routing_topic", msg.encode("utf-8"))
    print(f"📤 Sent: {msg}")
    producer.flush()

print("✔ All messages sent")
