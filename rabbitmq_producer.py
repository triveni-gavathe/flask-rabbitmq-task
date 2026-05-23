  
import pika
import json
import uuid
from config import RABBITMQ_HOST, QUEUE_NAME, RABBITMQ_PASSWORD, RABBITMQ_PORT, RABBITMQ_USER

def send_to_queue(data):
    try:
        credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASSWORD)
        params = pika.ConnectionParameters(host=RABBITMQ_HOST, port=RABBITMQ_PORT, credentials=credentials)
        connection = pika.BlockingConnection(params)
        channel = connection.channel()

        channel.queue_declare(queue=QUEUE_NAME, durable=True)

        payload = {
            "id": str(uuid.uuid4()),
            "task": "process_item",
            "args": [data],
            "kwargs": {}
        }

        channel.basic_publish(
            exchange="",
            routing_key=QUEUE_NAME,
            body=json.dumps(payload),
            properties=pika.BasicProperties(delivery_mode=2,
            content_type="application/json",
            content_encoding="utf-8")
        )

        connection.close()
        print(f"sent to queue: {data}")
        return True

    except pika.exceptions.AMQPConnectionError:
        print("rabbitmq not running")
        return False
    except Exception as e:
        print(f"something went wrong: {e}")
        return False    