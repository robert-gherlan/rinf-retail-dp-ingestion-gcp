import time
import csv
import json
import sys
from google.cloud import pubsub_v1
from google.api_core.exceptions import NotFound
from concurrent import futures

sys.stdin.reconfigure(encoding='utf-8')
sys.stdout.reconfigure(encoding='utf-8')

GCP_PROJECT = "rinf-retail-dp-products"
PUBSUB_TOPIC = "rinf-retail-ingestion-raw-products-v1"
CSV_FILE_PATH = "input/products.csv"


def csv_to_pubsub(source_file_name: str):
    # Configure the batch to publish as soon as there are 10 messages or 1 KiB of data, or 1 second has passed.
    batch_settings = pubsub_v1.types.BatchSettings(
        max_messages=100,  # default 100
        max_bytes=1024,  # default 1 MB
        max_latency=10,  # default 10 ms
    )
    publisher = pubsub_v1.PublisherClient(batch_settings=batch_settings)
    topic_path = publisher.topic_path(project=GCP_PROJECT, topic=PUBSUB_TOPIC)
    try:
        publisher.get_topic(topic=topic_path)
    except NotFound:
        publisher.create_topic(name=topic_path)
    publish_futures = []

    # Resolve the publish future in a separate thread.
    def done_callback(future: pubsub_v1.publisher.futures.Future) -> None:
        message_id = future.result()
        print(f"Published the PubSub message successfully: {message_id}")

    with open(source_file_name, 'r', encoding='utf-8') as csv_file:
        reader = csv.DictReader(csv_file)
        message_counter = 0
        for row in reader:
            # Convert each row to JSON and then to bytes
            message_data = json.dumps(row).encode('utf-8')

            # Publish the message
            try:
                publish_future = publisher.publish(
                    topic=topic_path, data=message_data)

                # Non-blocking. Allow the publisher client to batch multiple messages.
                publish_future.add_done_callback(done_callback)
                publish_futures.append(publish_future)
                message_counter = message_counter + 1
                time.sleep(0.01)
            except Exception as e:
                print(f"Error publishing message: {e}")

        print(f'{message_counter} messages were sent.')

        futures.wait(publish_futures, return_when=futures.ALL_COMPLETED)
        print(f"Published messages with batch settings to {topic_path}.")


def main():
    csv_to_pubsub(source_file_name=CSV_FILE_PATH)


if __name__ == "__main__":
    main()
