"""Simple Kafka producer placeholder
"""
from time import sleep


def produce_messages(topic: str, messages: list, interval_seconds: float = 1.0):
    """Placeholder that simulates producing messages to Kafka by printing them."""
    for msg in messages:
        print(f"Producing to {topic}: {msg}")
        sleep(interval_seconds)


if __name__ == "__main__":
    produce_messages("orders", [{"order_id": 1, "amount": 100}])
