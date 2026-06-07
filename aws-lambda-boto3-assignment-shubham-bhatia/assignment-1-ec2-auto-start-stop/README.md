# Assignment 1: Automated Instance Management Using AWS Lambda and Boto3

## Objective

Automatically stop and start EC2 instances based on their tags using AWS Lambda and Boto3.

## AWS Services Used

- AWS Lambda
- Amazon EC2
- IAM
- CloudWatch Logs

## Setup

1. Created two EC2 instances.
2. Added the following tags:
   - First instance: `Action = Auto-Stop`
   - Second instance: `Action = Auto-Start`
3. Created an IAM role for Lambda.
4. Attached `AmazonEC2FullAccess` policy to the Lambda role.
5. Created a Lambda function using Python 3.x.
6. Added the code from `lambda_function.py`.

## Testing

1. Manually invoked the Lambda function.
2. Checked CloudWatch logs.
3. Verified in the EC2 dashboard that:
   - The instance tagged `Auto-Stop` was stopped.
   - The instance tagged `Auto-Start` was started.

## Screenshots

Add screenshots in:

```text
screenshots/assignment-1/
```

Recommended screenshots:

- EC2 instances with tags
- Lambda code
- Lambda test result
- CloudWatch logs
- EC2 instance states after execution

