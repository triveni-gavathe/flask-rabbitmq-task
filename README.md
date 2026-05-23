# Flask RabbitMQ  Celery Task

this is a backend task i built using flask, rabbitmq and celery. basically it has two api endpoints one for adding items and one for testing concurrent requests using threading.

## what this project does

- you can add an item through a POST api
- the item gets saved in sqlite db with status as pending
- then it goes to rabbitmq queue
- celery worker picks it up and marks it as completed in db
- there is also a GET api that fires 5 requests at the same time using threading and tells you how long it took

## technologies used

- Python
- Flask
- RabbitMQ
- Celery
- SQLite
- Pika
- Threading

## how to run

first install rabbitmq on your system
download erlang 26 and rabbitmq 3.12 and install erlang first then rabbitmq

install python libraries
```bash
pip install -r requirements.txt
```

open terminal 1 and run flask

```bash
python app.py
``````
Server starts on http://localhost:5000
SQLite DB file (items.db) gets created automatically on first run.

---
open terminal 2 and run celery worker
```bash
celery -A celery_app worker --loglevel=info -Q items_queue --pool=solo
```
## api endpoints

POST /items
url: http://127.0.0.1:5000/items
body: {"item": "book"}
response: 202

GET /concurrent
url: http://127.0.0.1:5000/fetch-data?delay_value=2
response: {"time_taken": 2.1}




## Files

```
app.py          → Flask API (producer + concurrent endpoint)
celery_app.py   → Celery worker (consumer)
rabbitmq_producer.py    → sends messages to RabbitMQ using pika
database.py     → SQLite helper functions
config.py       → all config values (db name, rabbit host, queue names etc)
requirements.txt
```

## notes

- make sure rabbitmq is running before starting flask and celery
- postman collection is included in the project folder for testing