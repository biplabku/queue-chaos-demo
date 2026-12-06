from celery import Celery

app = Celery("example", broker="redis://localhost:6379/0")
app.conf.update(
    task_acks_late=True,                # ack after the task finishes, so a killed worker's task is redelivered
    task_reject_on_worker_lost=True,
    worker_prefetch_multiplier=1,
    broker_transport_options={"visibility_timeout": 10},
)


@app.task
def add(x, y):
    return x + y
