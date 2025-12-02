from confluent_kafka import Consumer, Producer

# Consumer for incoming messages
consumer_conf = {
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'router-group',
    'auto.offset.reset': 'earliest'
}

consumer = Consumer(consumer_conf)
consumer.subscribe(['routing_topic'])

# Producer for routing messages
producer = Producer({'bootstrap.servers': 'localhost:9092'})

print("🔁 Router started… Waiting for messages")

def route(msg):
    text = msg.lower()
    if "ram" in text:
        return "agent_ram"
    if "sita" in text:
        return "agent_sita"
    return "agent_default"

while True:
    msg = consumer.poll(1.0)
    if not msg:
        continue
    if msg.error():
        print("Error:", msg.error())
        continue
    
    value = msg.value().decode("utf-8")
    topic = route(value)
    producer.produce(topic, value.encode("utf-8"))
    producer.flush()

    print(f"🔀 Routed '{value}' → {topic}")
