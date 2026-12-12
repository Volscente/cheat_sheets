# Introduction

##  Definitions

### Streaming

One interesting definition of streaming data is: _"A type of data processing engine that is designed with infinite datasets in mind."_. This is very different from just saying "low latency" data. It is not the same concept.

### Dataset Cardinality

If we are talking about "infinite" datasets, we are referring to their "Cardinality", namely their size. We could also talk about "Bound" and "Unbound" datasets.

### Dataset Constitution

Another important aspect of a dataset is its "Constitution": Table (holistic view of the data at a specific point in time) and Stream (element-by-element view of the evolution of the data).

### Data Correctness

Even streaming systems should have a mechanism for checkpointing data to a spefici time, in order to be able to restore them in case of a machine failure.

## Rationale

Why do we want to use streaming data?

- Streaming data offers lower latency for business data analysis on top of such data. You essentially got the data faster, maybe even in real time! Think about financial use cases.
- Streaming data are actually how most of our systems work nowadays. Offline or bulk transational systems are just simplification of actual stream systems.

## Time Processing

### Why it is Important?

It is important to have good tools for reasoning about time when dealing with unbounded datasets.

### Time Domains

There are typically two domains we care about

- Even Time - It is the time at which an event occurs.
- Processing Time - It is the time at which the event is observed by the system.

In an ideal world, these two times should always be equal and events are processed as soon as they occur.

### Skeweness

In reality there is a skeweness between Event time and Processing time, due to:

- Resource limitation (e.g., CPU, network, etc.)
- Software causes such as distributed logic
- Features of the data themselves

The main limitation derived from such skeweness is that it is not safe to assume that an event occur when our system is able to process it. We therefore would never be able to know the prices time when the event occurs. This skeweness is not fixed over time, which results in even more problems.

### Windowing

One technique to cope with time skeweness is "Windowing": chopping up a dataset into finite pieces along temporal boundaries. Essentially creating windows of data points bounded by a specific time interval.

However this introduces some problem regarding the correctness and compelteness of the data inside each window. Maybe the series is not complete, or even not correct.

There are 3 strategies for windowing:

- **Fixed Window:** The segments have a fixed-size temporal length. The might be applied uniformly across the entire dataset (_aligned windows_) or might be dynamically adapted by key or partition (_unaligned windows_). For example we might want a different window size for the `user_id` and the `device_id`.
- **Sliding Windows:** The segments are not only defined by a temporal length, but also by a period. If the period is less than the lenght, the windows overlap. If the period equals to the length, we have Fixed Windows. The Sliding Windows might be, as well as fixed windows, aligned or unaligned.
- **Sessions:** The windows are dynamic and they are terminated by a gap of inactivity greater than some timeout. Very good for analysing user behaviour over time. Canonical example of unaligned windows.

![Windowing Strategies](./images/windowing.png)

## Data Processing Patterns

### Data Processing

In this section we want to explore how to process data depending on what kind of data are we dealing with. The main division would be of course between Bounded Data and Unbounded Data.

We'll review some common patterns in order to processing such data.

### Bounded Data

#### MapReduce

The most typical data processing pattern for bounded data is the _Batch Processing_. One classic example of this approach is _MapReduce_.

Users specify a map function that processes a key/value pair to generate a set of intermediate key/value pairs, and a reduce function that merges all intermediate values associated with the same intermediate key.

### Unbounded Data

#### Batch Data

The overall concept is to slicing up Unbounded Data into a collection of bounded datasets appropriated for the batch processing.

This can be achieved in two different ways:

- **Fixed Windows** - Divide the dataset into fixed-size windows and process them. In most systems though, such approach suffers from the _Completeness_ problem. The problem is: Do I have 100% of the data that actually belongs to this specific time window, or is some of it still on the way? What if some of your events are delayed en route to the logs due to a network partition?
- **Sessions** - Sessions are typically defined as periods of activity (e.g., for a specific user) terminated by a gap of inactivity. It another way of creating windows essentially. Maybe a little bit more sophisticated. However you might end up with a same session splitted across two batches.

#### Streaming Data

Such data are not just characterised by an infinite amount of data (unbounded), but also by data **highly unordered** with respect to even times and **varying event-time skew**. The last point implies that we can not just assume we'll always see most of the data for a given event time X within some constant epsilon of time Y. Maybe the last data for that event time X will come much later on in the future.

Dealing with such data processing can be addressed with four approaches:

- **Time-Agnostic:** Time is irrelevant here. It is data driven, basically a data delivery system. One example is a _Filtering_ system, where for example we filter only data relevant for a specific domain. Another example is the _Inner Joints_ where the system waits for two data packets from two different sources, and then emit the join of those packets. Time in both example is irrelevant, but they are still processing unbounded data.
- **Approximation Algorithms:** They are used to retrieve answers from streaming unbounded data when have very limited amount of memory. One example is _Streaming K-Means_. Instead of loading an entire dataset into RAM and running k-means over multiple passes, the algorithm updates cluster centroids incrementally as each single event arrives, gradually forgetting older points (decay).
- **Windowing by Processing Time:** The sytem buffers up incoming data into a window untile some amount of processing time has passed. Imagine like a five-minute fixed windows. After 5 min, the streaming system closes the window. It's a very simple system and it is good for looking at the behaviour of a source "as it is observed". Unfortunately reality is much more complex. Imagine that a mobile device loses connectivity. Once the mobile device is back online, the data are sent, but this would create an even-time skeweness of minutes, or even days.
- **Windowing by Event Time:** It solves the above problem by window data by their event times rather than processing time. We observe data in finite chunks that reflect the times at which those events actually happened. However, this system has two major drawbacks. One is _Buffering_: since the extended window lifetimes, more buffering of data is required. Another one is _Completeness_: how do we know that the window is complete and holds all the data of that event? In truth, we simply don't. This really depends on the nature of the event we're recording. A running might be easy because it happens in a span of few hours.

## Software and Libraries

- [Redpand](https://docs.redpanda.com/home/) - Redpanda is an event streaming platform: it provides the infrastructure for streaming real-time data.
- [Confluence Kafka API - SDK Documentation](https://docs.confluent.io/platform/current/clients/confluent-kafka-python/html/index.html) - Python client for Apache Kafka.
