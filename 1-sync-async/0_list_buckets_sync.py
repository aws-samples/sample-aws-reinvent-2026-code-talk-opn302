# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

"""List your Amazon S3 buckets with the new SDK's synchronous client."""

import os

from aws_sdk_s3 import S3Client, S3Config

REGION = os.environ.get("AWS_REGION", "us-west-2")

config = S3Config.resolve(region=REGION)
with S3Client(config=config) as s3:
    response = s3.list_buckets(max_buckets=10)
    for bucket in response.buckets or []:
        print(bucket.name)
