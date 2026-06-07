# Assignment 2: Automated S3 Bucket Cleanup Using AWS Lambda and Boto3

## Objective

Automatically delete files older than 30 days from a specific S3 bucket.

## AWS Services Used

- AWS Lambda
- Amazon S3
- IAM
- CloudWatch Logs

## Setup

1. Created an S3 bucket named `lambda-s3-cleanup-shubham-2026`.
2. Uploaded multiple test files.
3. Created an IAM role for Lambda.
4. Attached `AmazonS3FullAccess` policy to the Lambda role.
5. Created a Lambda function using Python 3.x.
6. Added the code from `lambda_function.py`.
7. Added the bucket name in the Lambda code.

## Testing

1. Manually invoked the Lambda function.
2. Checked the Lambda execution result.
3. Checked CloudWatch logs.
4. Verified in the S3 dashboard that old files were deleted.

## Bucket Used

```text
lambda-s3-cleanup-shubham-2026
```

## Screenshots

Add screenshots in:

```text
screenshots/assignment-2/
```

Recommended screenshots:

- S3 bucket before cleanup
- Lambda code
- Lambda test result
- CloudWatch logs showing deleted objects
- S3 bucket after cleanup
