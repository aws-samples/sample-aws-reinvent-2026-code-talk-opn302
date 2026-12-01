# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

"""Same call as 0_list_buckets_sync.py, made with the asynchronous client."""

import asyncio
import os

from aws_sdk_s3 import AsyncS3Client, AsyncS3Config

REGION = os.environ.get("AWS_REGION", "us-west-2")


async def main() -> None:
    config = await AsyncS3Config.resolve(region=REGION)
    async with AsyncS3Client(config=config) as s3:
        response = await s3.list_buckets(max_buckets=10)
        for bucket in response.buckets or []:
            print(bucket.name)


asyncio.run(main())
