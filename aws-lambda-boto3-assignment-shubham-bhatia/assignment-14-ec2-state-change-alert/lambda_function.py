import boto3


sns = boto3.client("sns")

SNS_TOPIC_ARN = "arn:aws:sns:ap-south-1:049705857432:ec2-state-change-alerts"


def lambda_handler(event, context):
    detail = event.get("detail", {})

    instance_id = detail.get("instance-id", "Unknown")
    state = detail.get("state", "Unknown")
    region = event.get("region", "Unknown")

    message = (
        "EC2 Instance State Change Alert\n\n"
        f"Instance ID: {instance_id}\n"
        f"New State: {state}\n"
        f"Region: {region}\n"
        "Notification Email: Shubham007@gmail.com"
    )

    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject="EC2 Instance State Change Alert",
        Message=message,
    )

    print(message)

    return {
        "statusCode": 200,
        "instance_id": instance_id,
        "state": state,
        "message": "SNS notification sent successfully",
    }

