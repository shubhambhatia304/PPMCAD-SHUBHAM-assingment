import boto3
from botocore.exceptions import ClientError


s3 = boto3.client("s3")


def bucket_has_encryption(bucket_name):
    try:
        s3.get_bucket_encryption(Bucket=bucket_name)
        return True
    except ClientError as error:
        error_code = error.response.get("Error", {}).get("Code")
        if error_code == "ServerSideEncryptionConfigurationNotFoundError":
            return False
        raise


def lambda_handler(event, context):
    response = s3.list_buckets()
    unencrypted_buckets = []

    for bucket in response["Buckets"]:
        bucket_name = bucket["Name"]

        if not bucket_has_encryption(bucket_name):
            unencrypted_buckets.append(bucket_name)
            print(f"Unencrypted bucket found: {bucket_name}")
        else:
            print(f"Bucket has encryption enabled: {bucket_name}")

    return {
        "statusCode": 200,
        "unencrypted_buckets": unencrypted_buckets,
    }

