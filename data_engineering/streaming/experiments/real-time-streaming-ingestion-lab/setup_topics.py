"""
Define a simple Kafka Client Admin that creates topics in Apache Kafka.
"""

# Import Standard Libraries
from confluent_kafka import KafkaError, KafkaException
from confluent_kafka.admin import AdminClient
from confluent_kafka.cimpl import NewTopic

# Create Admin Client (Using Kafka standard port)
admin_client = AdminClient({"bootstrap.servers": "localhost:9092"})

# Define a topic
topic_raw_events = NewTopic("raw-events", num_partitions=3, replication_factor=1)

# Create the topic through the admin client
futures = admin_client.create_topics([topic_raw_events])

# Unpack both the topic name (key) and the future (value)
for topic_name, future in futures.items():
    try:
        future.result()  # Blocks until the topic is created
        print(f"Topic '{topic_name}' created successfully.")
    except KafkaException as e:
        # Extract the error
        error = e.args[0]

        # Distinguish the error
        if error.code() == KafkaError.TOPIC_ALREADY_EXISTS:
            print(f"Topic '{topic_name}' already exists—skipping.")
        else:
            print(f"Kafka error creating '{topic_name}': {error.str()}")
