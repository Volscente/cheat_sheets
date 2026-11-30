"""
Topics in Streaming context are like database tables holding messages.
Partitions are the underlying ordered log files
that allows to split data between workers for parallel processing.
Imagine partitions such
"""

# Import Standard Libraries
from confluent_kafka.admin import AdminClient
from confluent_kafka.cimpl import NewTopic

# Create Admin Client (Using Kafka standard port)
admin = AdminClient({"bootstrap.servers": "localhost:9092"})

# Create a topic
topic = NewTopic("raw-events", num_partitions=3, replication_factor=1)
