# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

"""Upload many files to Amazon S3 concurrently, a limited number at a time.

Use this pattern for large batches, where starting every upload at once can
exhaust connections or get throttled by Amazon S3.
"""

import asyncio
import os
import time

from aws_sdk_s3 import AsyncS3Client, AsyncS3Config

REGION = os.environ.get("AWS_REGION", "us-west-2")
# Set S3_BUCKET to a bucket you own.
BUCKET = os.environ.get("S3_BUCKET", "amzn-s3-demo-bucket")
COUNT = 50
MAX_IN_FLIGHT = 10  # Upload at most this many files at once.


async def upload(s3: AsyncS3Client, limit: asyncio.Semaphore, key: str) -> None:
    # Wait for a free slot, so only MAX_IN_FLIGHT uploads run at the same time.
    async with limit:
        await s3.put_object(bucket=BUCKET, key=key, body=f"hello from {key}".encode())


async def main() -> None:
    config = await AsyncS3Config.resolve(region=REGION)
    limit = asyncio.Semaphore(MAX_IN_FLIGHT)
    async with AsyncS3Client(config=config) as s3:
        keys = [f"opn302-demo/file-{i}.txt" for i in range(COUNT)]
        start = time.perf_counter()
        await asyncio.gather(*(upload(s3, limit, key) for key in keys))
        elapsed = time.perf_counter() - start

    print(f"{COUNT} uploads, {MAX_IN_FLIGHT} at a time: {elapsed * 1000:.0f} ms")


asyncio.run(main())
