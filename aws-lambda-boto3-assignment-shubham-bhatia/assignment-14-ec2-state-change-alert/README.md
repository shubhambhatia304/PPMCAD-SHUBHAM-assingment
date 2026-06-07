# Assignment 14: Monitor EC2 Instance State Changes Using AWS Lambda, Boto3, and SNS

## Objective

Monitor EC2 instance state changes and send an SNS email notification whenever an instance is started, stopped, or changes state.

## AWS Services Used

- AWS Lambda
- Amazon EC2
- Amazon SNS
- Amazon EventBridge
- IAM
- CloudWatch Logs

## Resources Used

```text
SNS Topic Name: ec2-state-change-alerts
SNS Topic ARN: arn:aws:sns:ap-south-1:049705857432:ec2-state-change-alerts
Email Subscription: Shubham007@gmail.com
AWS Region: ap-south-1
Lambda Function Name: ec2-state-change-alert
IAM Role Name: lambda-ec2-state-alert-role
```

## Setup

1. Created an SNS topic named `ec2-state-change-alerts`.
2. Subscribed the email address `Shubham007@gmail.com` to the SNS topic.
3. Confirmed the SNS subscription from email.
4. Created an IAM role for Lambda.
5. Attached permissions for EC2 read access and SNS publish access.
6. Created a Lambda function using Python 3.12.
7. Added the code from `lambda_function.py`.
8. Added the SNS Topic ARN in the Lambda code.

## Sample Test Event

```json
{
  "version": "0",
  "id": "test-event",
  "detail-type": "EC2 Instance State-change Notification",
  "source": "aws.ec2",
  "account": "049705857432",
  "time": "2026-06-07T10:00:00Z",
  "region": "ap-south-1",
  "detail": {
    "instance-id": "i-1234567890abcdef0",
    "state": "stopped"
  }
}
```

## Testing

1. Manually invoked the Lambda function with the test event.
2. Checked the Lambda execution result.
3. Verified that the function published a notification to SNS.
4. Checked CloudWatch logs for the EC2 state change alert message.
5. Confirmed the SNS email notification.

## Screenshots

Add screenshots in:

```text
screenshots/assignment-14/
```

Recommended screenshots:

- SNS topic page
- Confirmed email subscription
- Lambda code
- Lambda test result
- CloudWatch logs
- Received SNS email notification

