"""
Define a simple admin with topics in Apache Kafka.
"""

# Import Standard Libraries
from confluent_kafka.admin import AdminClient
from confluent_kafka.cimpl import NewTopic

# Create Admin Client (Using Kafka standard port)
admin_client = AdminClient({"bootstrap.servers": "localhost:9092"})

# Define a topic
topic_raw_events = NewTopic("raw-events", num_partitions=3, replication_factor=1)

# Create the topic through the admin client
try:
    futures = admin_client.create_topics([topic_raw_events])
    for item in futures:
        print(item.result())
except:  # noqa: E722
    print("Wait")
