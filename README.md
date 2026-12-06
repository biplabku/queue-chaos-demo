# queue-chaos demo

A tiny Celery app with the default ack settings, checked in CI by
[queue-chaos](https://github.com/biplabku/queue-chaos).

- `main` uses Celery's defaults (`task_acks_late=False`): the message is acked when the task starts, so a worker
  that gets killed mid-task loses it. The queue-chaos job fails and says which setting to change.
- The [fix PR](../../pulls) turns on `task_acks_late` and `task_reject_on_worker_lost`. Same check, green.

The workflow is [.github/workflows/queue-chaos.yml](.github/workflows/queue-chaos.yml): install your app's
requirements, then point the action at your Celery app. Locally:

```bash
pip install queue-chaos -r requirements.txt
queue-chaos check celery --app proj.celery:app --quick
```
