# Native sync and async

The AWS SDK for Python v4 ships a synchronous and an asynchronous client in every
service package. These examples use Amazon Simple Storage Service (Amazon S3) to
show the following:

- The same call with the AWS SDK for Python (Boto3), the new sync client, and the
  new async client
- Async calls awaited one at a time, compared with the same calls run concurrently
  with `asyncio.gather`

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.12 or later
- AWS credentials. For setup options, see
  [Authenticating with AWS](https://docs.aws.amazon.com/sdk-for-python/v4/guide/getting-started-authentication.html)
  in the AWS SDK for Python v4 developer guide.
- An Amazon S3 bucket that you own.
  - The examples use the `us-west-2` AWS Region. To use another Region, change
    `REGION` in each example.
  - The upload examples write small text files under the `opn302-demo/` prefix.

## Setup

```sh
uv sync
```

In each upload example, replace the placeholder bucket name with your own:

```python
BUCKET = "amzn-s3-demo-bucket"  # Replace with your own bucket name.
```

## Run the examples

The following table lists the examples in the order to run them.

| File | What it shows |
|---|---|
| `0_list_buckets_boto3.py` | List buckets with Boto3 |
| `0_list_buckets_sync.py` | The same call with the new SDK's sync client |
| `1_list_buckets_async.py` | The same call with the async client |
| `2_sequential_uploads.py` | 10 uploads, awaited one at a time |
| `3_concurrent_uploads.py` | The same 10 uploads with `asyncio.gather` |

```sh
uv run 0_list_buckets_boto3.py
uv run 0_list_buckets_sync.py
uv run 1_list_buckets_async.py
uv run 2_sequential_uploads.py
uv run 3_concurrent_uploads.py
```

The upload examples make one untimed request first. It resolves credentials
and opens a connection, which a real application does once, so the timing
compares only the uploads.

### Extras

The following table lists more async patterns that build on the upload examples.

| File | What it shows |
|---|---|
| `extras/bounded_uploads.py` | Limit how many uploads run at once with `asyncio.Semaphore` |
| `extras/task_group_uploads.py` | `asyncio.TaskGroup` with one `asyncio.timeout()` for the whole batch |

```sh
uv run extras/bounded_uploads.py
uv run extras/task_group_uploads.py
```

## Clean up

The examples upload files to `opn302-demo/` in your bucket. To remove them, run
the following command. Replace `amzn-s3-demo-bucket` with your bucket name.

```sh
aws s3 rm s3://amzn-s3-demo-bucket/opn302-demo/ --recursive
```
