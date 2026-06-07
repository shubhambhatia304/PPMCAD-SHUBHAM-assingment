# Assignment 3: Monitor Unencrypted S3 Buckets Using AWS Lambda and Boto3

## Objective

Detect S3 buckets that do not have server-side encryption enabled.

## AWS Services Used

- AWS Lambda
- Amazon S3
- IAM
- CloudWatch Logs

## Setup

1. Created/used multiple S3 buckets.
2. Enabled server-side encryption on some buckets.
3. Left at least one bucket without server-side encryption for testing.
4. Created an IAM role for Lambda.
5. Attached `AmazonS3ReadOnlyAccess` policy to the Lambda role.
6. Created a Lambda function using Python 3.x.
7. Added the code from `lambda_function.py`.

## Testing

1. Manually invoked the Lambda function.
2. Checked the Lambda execution result.
3. Reviewed CloudWatch logs.
4. Confirmed that unencrypted bucket names were printed in the logs.

## Buckets Checked

```text
lambda-encryption-check-shubham-2026
lambda-s3-cleanup-shubham-2026
```

Both buckets showed server-side encryption enabled during testing.

## Screenshots

Add screenshots in:

```text
screenshots/assignment-3/
```

Recommended screenshots:

- S3 bucket encryption settings
- Lambda code
- Lambda test result
- CloudWatch logs showing unencrypted buckets
