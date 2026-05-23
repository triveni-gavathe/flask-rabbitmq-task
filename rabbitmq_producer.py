      
import pika, json, uuid   
from config import (RABBITMQ_HOST,
                    QUEUE_NAME,
                    EXCHANGE, RABBITMQ_PASSWORD, RABBITMQ_PORT, RABBITMQ_USER, ROUTING_KEY)

def send_to_queue(data):
    try:
        credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASSWORD)
        connenction_params = pika.ConnectionParameters(host=RABBITMQ_HOST, port=RABBITMQ_PORT, credentials=credentials)
        connection = pika.BlockingConnection(connenction_params)
        channel = connection.channel()
        channel.exchange_declare(
            exchange=EXCHANGE, exchange_type='direct', durable=True
        )

        channel.queue_declare(queue=QUEUE_NAME, durable=True, arguments={'x-queue-type': 'classic'})
        channel.queue_bind(exchange=EXCHANGE, queue=QUEUE_NAME, routing_key=ROUTING_KEY)

        celery_payload = {
            "id": str(uuid.uuid4()), 
            "task": "process_item",
            "args": [data],
            "kwargs": {}
        }

        channel.basic_publish(
            exchange='',
            routing_key=QUEUE_NAME,
            body=json.dumps(celery_payload),  
            properties=pika.BasicProperties(
                delivery_mode=2,
                content_type="application/json",
                content_encoding="utf-8"
            )
        )
        connection.close()
        print(f"message sent to queue: {data}")
        return True

    except pika.exceptions.AMQPConnectionError:
        print("could not connect to rabbitmq, is it running?")
    except Exception as e:
        print(f"error sending to queue: {e}")
        return False        