Kafka-Based Stateless + Stateful Routing System

A simple Kafka routing simulation demonstrating how a stateless service becomes stateful using Kafka topics, partitions, and message flow.

--> Objective

Design a service that is:

Stateless

No in-memory storage

No local database

Multiple instances can scale horizontally

But Behaves Stateful using Kafka

Kafka partitions store routing state

Consumer groups manage distributed routing

Topic compaction ensures latest assignments are preserved

This system simulates customer → router → agent mapping using Kafka.

--> System Architecture
Producer  →  routing_topic  →  Router Service  →  assigned_topic  →  Consumers

1. Producer

Sends sample customer messages such as:

Message 0 from Ram
Message 1 from Sita

2. Router (Core Logic)

Consumes from routing_topic

Applies stateless hash-based routing

Picks an agent based on customer name

Publishes assigned results to assigned_topic

3. Consumer

Listens to assigned_topic

Displays final routed output

--> Routing Logic Used

The router decides the agent like this:

agent = AGENTS[ hash(customer_name) % len(AGENTS) ]


This makes routing:

Consistent

Stateless on service side

Stateful through Kafka partitioning

--> Running with Docker
1. Start Kafka + Zookeeper
docker compose up -d

2. Create topics if needed
docker exec -it kafka kafka-topics --create \
  --topic routing_topic --bootstrap-server localhost:9092 \
  --partitions 1 --replication-factor 1

3. Install Python dependencies
pip install -r requirements.txt

4. Run services
python producer.py
python router.py
python consumer.py

📂 Project Structure
kafka_assignment/
│── producer.py
│── consumer.py
│── router.py
│── docker-compose.yml
│── requirements.txt
│── README.md  ← (THIS FILE)

Sample Outputs
Producer
Producer started… Sending messages
Sent: Message 0 from Ram
Sent: Message 1 from Sita
✔ All messages sent

✅ Router
🔁 Router running…
📥 Received: Message 0 from Ram
➡ Routed to: Agent-1
📤 Published to assigned_topic

--> Consumer
--> Assignment received:
Customer: Ram → Agent: Agent-1

--> Why This Assignment Matters

This demonstrates:

✔ Kafka partition strategy
✔ Stateless microservices
✔ Distributed and fault-tolerant routing
✔ Consumer group scalability
✔ How state is managed through Kafka rather than in the service

--> Final Notes

✔ Kafka setup
✔ Producer
✔ Consumer
✔ Router logic
✔ Topics created
✔ End-to-end message flow working


