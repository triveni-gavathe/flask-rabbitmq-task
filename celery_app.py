
from celery import Celery
from database import mark_completed
from config import BROKER_URL



app = Celery('tasks', broker=BROKER_URL)
app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    task_default_queue='items_queue',
    task_create_missing_queues=True,
    worker_mingle=False,
    worker_gossip=False,
)


@app.task(name='process_item')
def process_item(data):
    item_id = data.get('id')
    item = data.get('item')

    print(f"Processing item: {item} {item_id}")

    mark_completed(item_id)

    print(f"Done: {item} ")
    