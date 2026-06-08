import json
import os
import boto3
from datetime import datetime, timezone

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ["ORDERS_TABLE"])

def lambda_handler(event, context):
    for record in event["Records"]:
        order = json.loads(record["body"])

        item = {
            "order_id": order["order_id"],
            "customer": order.get("customer", "unknown"),
            "item": order.get("item", "unknown"),
            "status": "processed",
            "processed_at": datetime.now(timezone.utc).isoformat()
        }

        table.put_item(Item=item)

    return {
        "statusCode": 200,
        "body": json.dumps({"status": "processed"})
    }
