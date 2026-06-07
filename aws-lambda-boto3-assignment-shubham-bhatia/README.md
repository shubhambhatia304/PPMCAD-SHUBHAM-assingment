# AWS Lambda and Boto3 Automation Assignment

This repository contains four completed AWS automation assignments using AWS Lambda and Python Boto3.

The assignment required completing any four tasks, providing Python Lambda code, documenting the steps followed, and adding screenshots of the AWS setup and test results.

## Student Submission Contents

This submission includes:

- Python code for all four Lambda functions
- Documentation for each completed assignment
- AWS resource names used during testing
- Screenshot folders for adding AWS console screenshots
- Main README documentation for GitHub submission

## Completed Assignments

```text
Assignment 1: Automated EC2 Instance Start/Stop Using Tags
Assignment 2: Automated S3 Bucket Cleanup
Assignment 3: Monitor Unencrypted S3 Buckets
Assignment 14: Monitor EC2 Instance State Changes Using Lambda, Boto3, and SNS
```

## AWS Region Used

```text
Asia Pacific (Mumbai) - ap-south-1
```

## Repository Structure

```text
aws-lambda-boto3-assignment/
├── assignment-1-ec2-auto-start-stop/
│   ├── lambda_function.py
│   └── README.md
├── assignment-2-s3-cleanup/
│   ├── lambda_function.py
│   └── README.md
├── assignment-3-s3-encryption-check/
│   ├── lambda_function.py
│   └── README.md
├── assignment-14-ec2-state-change-alert/
│   ├── lambda_function.py
│   └── README.md
└── screenshots/
    ├── assignment-1/
    ├── assignment-2/
    ├── assignment-3/
    └── assignment-14/
```

## Assignment 1: Automated EC2 Instance Start/Stop

### Objective

Automatically stop and start EC2 instances based on the value of their `Action` tag.

### AWS Services Used

```text
AWS Lambda
Amazon EC2
IAM
CloudWatch Logs
```

### EC2 Instances Used

```text
Auto-Stop Instance ID: i-09851e9dac88b5000
Auto-Start Instance ID: i-04929930762524c0f
```

### Tags Used

```text
Instance 1:
Key: Name
Value: Lambda-Auto-Stop-Instance

Key: Action
Value: Auto-Stop

Instance 2:
Key: Name
Value: Lambda-Auto-Start-Instance

Key: Action
Value: Auto-Start
```

### IAM Role

```text
Role Name: lambda-ec2-auto-start-stop-role
Policy Used: AmazonEC2FullAccess
```

### Lambda Function

```text
Function Name: ec2-auto-start-stop
Runtime: Python 3.12
Code File: assignment-1-ec2-auto-start-stop/lambda_function.py
```

### Testing Result

The Lambda function was manually invoked and successfully found the EC2 instances using their tags.

Test output:

```text
Stopped instances: ['i-09851e9dac88b5000']
Started instances: ['i-04929930762524c0f']
Status: Succeeded
```

## Assignment 2: Automated S3 Bucket Cleanup

### Objective

Automatically scan an S3 bucket and delete objects older than 30 days.

### AWS Services Used

```text
AWS Lambda
Amazon S3
IAM
CloudWatch Logs
```

### S3 Bucket Used

```text
lambda-s3-cleanup-shubham-2026
```

### IAM Role

```text
Role Name: lambda-s3-cleanup-role
Policy Used: AmazonS3FullAccess
```

### Lambda Function

```text
Function Name: s3-old-file-cleanup
Runtime: Python 3.12
Code File: assignment-2-s3-cleanup/lambda_function.py
```

### Testing Result

The Lambda function was manually invoked and successfully scanned the S3 bucket.

Because the uploaded test file was new, there were no files older than 30 days.

Test output:

```text
Status: Succeeded
Bucket: lambda-s3-cleanup-shubham-2026
No objects older than 30 days were found.
Deleted objects: []
```

## Assignment 3: Monitor Unencrypted S3 Buckets

### Objective

Check all S3 buckets in the AWS account and identify buckets that do not have server-side encryption enabled.

### AWS Services Used

```text
AWS Lambda
Amazon S3
IAM
CloudWatch Logs
```

### Buckets Checked

```text
lambda-encryption-check-shubham-2026
lambda-s3-cleanup-shubham-2026
```

### IAM Role

```text
Role Name: lambda-s3-encryption-check-role
Policy Used: AmazonS3ReadOnlyAccess
```

### Lambda Function

```text
Function Name: s3-encryption-check
Runtime: Python 3.12
Code File: assignment-3-s3-encryption-check/lambda_function.py
```

### Testing Result

The Lambda function was manually invoked and successfully checked bucket encryption settings.

Test output:

```text
Status: Succeeded
Unencrypted buckets: []
Bucket has encryption enabled: lambda-encryption-check-shubham-2026
Bucket has encryption enabled: lambda-s3-cleanup-shubham-2026
```

## Assignment 14: Monitor EC2 Instance State Changes

### Objective

Send an SNS notification when an EC2 instance state change event is received by Lambda.

### AWS Services Used

```text
AWS Lambda
Amazon EC2
Amazon SNS
Amazon EventBridge
IAM
CloudWatch Logs
```

### SNS Topic

```text
Topic Name: ec2-state-change-alerts
Topic ARN: arn:aws:sns:ap-south-1:049705857432:ec2-state-change-alerts
Subscribed Email: Shubham007@gmail.com
```

### IAM Role

```text
Role Name: lambda-ec2-state-alert-role
Policies Used:
AmazonEC2ReadOnlyAccess
AmazonSNSFullAccess
```

### Lambda Function

```text
Function Name: ec2-state-change-alert
Runtime: Python 3.12
Code File: assignment-14-ec2-state-change-alert/lambda_function.py
```

### Sample Test Event Used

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

### Testing Result

The Lambda function was manually invoked and successfully published an SNS notification.

Test output:

```text
Status: Succeeded
SNS notification sent successfully
```

## Screenshots To Add

Screenshots should be added in these folders before final submission:

```text
screenshots/assignment-1/
screenshots/assignment-2/
screenshots/assignment-3/
screenshots/assignment-14/
```

Recommended screenshots:

- Lambda code for each assignment
- Lambda test result for each assignment
- CloudWatch logs for each assignment
- EC2 instances and tags for Assignment 1
- S3 bucket and object view for Assignment 2
- S3 encryption settings for Assignment 3
- SNS topic, subscription, and email alert for Assignment 14

## Final Submission

Upload this repository to GitHub and submit the GitHub repository link.

Recommended repository name:

```text
aws-lambda-boto3-automation-assignment
```

## Cleanup Notes

- AWS resource names used during testing are already included in the code and documentation.
- Screenshots should be added inside the `screenshots` folder after testing in AWS.
- AWS resources should be deleted after testing to avoid charges.

Resources to clean up after grading/testing:

```text
Terminate EC2 instances
Delete test S3 buckets and files
Delete Lambda functions
Delete SNS topic and subscription
Delete unused IAM roles
```
