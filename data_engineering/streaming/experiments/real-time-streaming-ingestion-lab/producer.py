"""
A producer that creates events for specific topics.
"""

# Import Standard Libraries
import json
import random

from confluent_kafka import Producer

# Define topic
topic_raw_events = "raw-events"

# Create the producer
producer = Producer({"bootstrap.servers": "localhost:9092"})


def delivery_report(err, msg):
    """
    Callback for the producer upon sending messages.
    """
    if err is not None:
        print(f"Delivery failed on reading for {msg.key().decode('utf8')}: {err}")
    else:
        print(f"{msg.key().decode('utf8')} - {msg.partition()} - {msg.offset()}")


# List of entities
entities = ["sensor-1", "sensor-2", "sensor-3"]

# Send messages
for i in range(12):
    # Select one entity
    picked_entity = random.choice(entities)

    # Create payload
    value = json.dumps({"entity": picked_entity, "sensor_value": i})

    # Send the messages
    producer.produce(
        topic=topic_raw_events,
        key=picked_entity.encode("utf-8"),
        value=value.encode("utf-8"),
        callback=delivery_report,
    )

    producer.poll(0)

producer.flush()
