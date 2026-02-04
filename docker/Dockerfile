FROM ubuntu:22.04

# Install Python 3.10 + pip + dependencies
RUN apt-get update && \
    apt-get install -y python3.10 python3-pip openjdk-11-jdk wget unzip && \
    update-alternatives --install /usr/bin/python python /usr/bin/python3.10 1

# Install PySpark
RUN pip install pyspark

# Set environment variables for Spark
ENV SPARK_HOME=/opt/spark
ENV PATH=$SPARK_HOME/bin:$PATH

# Download Spark
RUN wget https://downloads.apache.org/spark/spark-3.5.0/spark-3.5.0-bin-hadoop3.tgz && \
    tar xvf spark-3.5.0-bin-hadoop3.tgz -C /opt/ && \
    mv /opt/spark-3.5.0-bin-hadoop3 /opt/spark && \
    rm spark-3.5.0-bin-hadoop3.tgz

WORKDIR /app
