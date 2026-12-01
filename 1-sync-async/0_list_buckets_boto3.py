# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

"""List your Amazon S3 buckets with Boto3, for comparison with the new SDK."""

import os

import boto3

REGION = os.environ.get("AWS_REGION", "us-west-2")

s3 = boto3.client("s3", region_name=REGION)
response = s3.list_buckets(MaxBuckets=10)
for bucket in response.get("Buckets", []):
    print(bucket["Name"])
