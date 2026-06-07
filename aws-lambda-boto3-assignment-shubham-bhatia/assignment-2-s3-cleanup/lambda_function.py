from datetime import datetime, timezone, timedelta
import boto3


s3 = boto3.client("s3")

BUCKET_NAME = "lambda-s3-cleanup-shubham-2026"
DAYS_OLD = 30


def lambda_handler(event, context):
    cutoff_date = datetime.now(timezone.utc) - timedelta(days=DAYS_OLD)
    deleted_objects = []

    paginator = s3.get_paginator("list_objects_v2")

    for page in paginator.paginate(Bucket=BUCKET_NAME):
        for obj in page.get("Contents", []):
            object_key = obj["Key"]
            last_modified = obj["LastModified"]

            if last_modified < cutoff_date:
                s3.delete_object(Bucket=BUCKET_NAME, Key=object_key)
                deleted_objects.append(object_key)
                print(f"Deleted object: {object_key}")

    if not deleted_objects:
        print("No objects older than 30 days were found.")

    return {
        "statusCode": 200,
        "bucket": BUCKET_NAME,
        "deleted_objects": deleted_objects,
    }
