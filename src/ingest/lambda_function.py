import json
import os
import uuid
import boto3

sqs = boto3.client("sqs")
QUEUE_URL = os.environ["QUEUE_URL"]

def lambda_handler(event, context):
    body = json.loads(event.get("body") or "{}")

    order_id = str(uuid.uuid4())

    message = {
        "order_id": order_id,
        "customer": body.get("customer", "unknown"),
        "item": body.get("item", "unknown"),
        "status": "accepted"
    }

    sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps(message)
    )

    return {
        "statusCode": 202,
        "body": json.dumps({
            "status": "accepted",
            "order_id": order_id
        })
    }
