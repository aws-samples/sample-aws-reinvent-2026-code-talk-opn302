# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

"""Upload files to Amazon S3 concurrently with asyncio.TaskGroup.

One timeout applies to the whole batch, not to each upload.
"""

import asyncio
import os
import time

from aws_sdk_s3 import AsyncS3Client, AsyncS3Config
from smithy_core.exceptions import SmithyError

REGION = os.environ.get("AWS_REGION", "us-west-2")
# Set S3_BUCKET to a bucket you own.
BUCKET = os.environ.get("S3_BUCKET", "amzn-s3-demo-bucket")
COUNT = 10
TIMEOUT_SECONDS = 10


async def upload(s3: AsyncS3Client, key: str) -> None:
    await s3.put_object(bucket=BUCKET, key=key, body=f"hello from {key}".encode())


async def main() -> None:
    config = await AsyncS3Config.resolve(region=REGION)
    async with AsyncS3Client(config=config) as s3:
        keys = [f"opn302-demo/file-{i}.txt" for i in range(COUNT)]
        start = time.perf_counter()

        try:
            # asyncio.timeout() limits how long the whole batch can take.
            # asyncio.TaskGroup waits for every task. If one fails, it cancels
            # the others and raises the errors together in an ExceptionGroup.
            async with asyncio.timeout(TIMEOUT_SECONDS):
                async with asyncio.TaskGroup() as tg:
                    for key in keys:
                        tg.create_task(upload(s3, key))
        except* TimeoutError:
            print(f"The uploads didn't finish within {TIMEOUT_SECONDS} seconds.")
        except* SmithyError as group:
            for error in group.exceptions:
                print(f"An upload failed: {error}")
        else:
            elapsed = time.perf_counter() - start
            print(f"{COUNT} uploads, task group: {elapsed * 1000:.0f} ms")


asyncio.run(main())
