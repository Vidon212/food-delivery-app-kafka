# Food Delivery App - Kafka

A simple food delivery application using Confluent Kafka for event streaming.

## Prerequisites

- [Docker](https://www.docker.com/)
- [Python 3](https://www.python.org/)

## Setup

1. **Create and Activate Virtual Environment**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### 1. Start Kafka Broker

Start the Kafka broker using Docker Compose:

```bash
docker-compose up -d
```

### 2. Run the Consumer

Start the consumer to listen for orders:

```bash
python consumer.py
```

### 3. Run the Producer

Run the producer to send a new order:

```bash
python producer.py
```

## Project Structure

- `producer.py`: Sends order events to the `orders` topic.
- `consumer.py`: Consumes and processes order events.
- `docker-compose.yaml`: Kafka infrastructure configuration (KRaft mode).
