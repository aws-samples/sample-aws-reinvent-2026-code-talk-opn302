# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

"""Upload files to Amazon S3 one at a time.

Each upload finishes before the next one starts, so the total is roughly the
sum of every upload. Compare with 3_concurrent_uploads.py.
"""

import asyncio
import os
import time

from aws_sdk_s3 import AsyncS3Client, AsyncS3Config

REGION = os.environ.get("AWS_REGION", "us-west-2")
# Set S3_BUCKET to a bucket you own.
BUCKET = os.environ.get("S3_BUCKET", "amzn-s3-demo-bucket")
COUNT = 10


async def upload(s3: AsyncS3Client, key: str) -> None:
    await s3.put_object(bucket=BUCKET, key=key, body=f"hello from {key}".encode())


async def main() -> None:
    config = await AsyncS3Config.resolve(region=REGION)
    async with AsyncS3Client(config=config) as s3:
        # The first request resolves credentials and opens a connection.
        # Real apps pay that once, so leave it out of the timing.
        await upload(s3, "opn302-demo/first-request.txt")

        keys = [f"opn302-demo/file-{i}.txt" for i in range(COUNT)]
        start = time.perf_counter()
        # One at a time: each upload finishes before the next one starts.
        for key in keys:
            await upload(s3, key)
        elapsed = time.perf_counter() - start

    print(f"{COUNT} uploads, one at a time: {elapsed * 1000:.0f} ms")


asyncio.run(main())
