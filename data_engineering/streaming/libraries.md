# Libraries

## Confluent - Apache kafka

### Important Classes & Functions

- `confluent_kafka.admin.AdminClient` - It is used to create, view, alter, and delete topics and resources.

### Topics

Topics in Streaming context are like database tables holding messages.

### Partitions

Partitions are the underlying ordered log files
that allows to split data between workers for parallel processing.
With num_partitions=3, "raw-events" is split into three separate queues (Partition 0, Partition 1, and Partition 2). When a producer sends a message, Kafka routes it to one of these three partitions (usually round-robin, or based on a message key).

### Replication Factor

The replication factor determines how many copies of each partition exist across different Kafka brokers in your cluster.

It is used for Fault Tolerance.

## RPK (Redpanda Command Line Interface)

### Commands

```bash
# Retrieve the list of topics 
rpk topic list

# Inside a Docker command
docker container exec -it redpanda-dev rpk topic list
```

## Apache Beam

### Introduction to Apache Beam

Apache Beam is a unified model for defining both batch and streaming data-parallel processing pipelines
