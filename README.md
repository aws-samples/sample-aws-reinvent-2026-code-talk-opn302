# Rethinking the AWS SDK for Python: Async, streaming, and more

Code examples from OPN302, an AWS re:Invent 2026 code talk about the AWS SDK for
Python v4.

> [!IMPORTANT]
> These examples use a developer preview release of the AWS SDK for Python v4
> (version 0.13.1). Don't use preview releases for production workloads. This is
> sample code for non-production use.

| # | Demo | What it shows |
|---|------|---------------|
| 1 | [`1-sync-async`](1-sync-async/) | Sync and async clients, with Amazon S3 calls run sequentially and concurrently |
| 2 | [`2-typing`](2-typing/) | Comparing typing between the two SDKs |
| 3 | [`3-modularity`](3-modularity/) | Per-service packages that install only what each service needs |
| 4 | [`4-streaming`](4-streaming/) | Bidirectional event streaming with Amazon Transcribe Streaming |
| 5 | [`5-codegen`](5-codegen/) | Generate a Python client for your own service from a Smithy model |
| 6 | [`6-bedrock-chat`](6-bedrock-chat/) | A terminal chat app that streams Claude's replies from Amazon Bedrock |

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.12 or later
- AWS credentials. For setup options, see
  [Authenticating with AWS](https://docs.aws.amazon.com/sdk-for-python/v4/guide/getting-started-authentication.html)
  in the AWS SDK for Python v4 developer guide. Demos 2, 3, and 5 don't need
  credentials.
- The demos use the `us-west-2` AWS Region. To use another Region, set
  `AWS_REGION`, for example `export AWS_REGION=us-east-1`.

Each demo is self-contained with its own virtual environment. See the README in
each directory for setup and run commands.

## Security

See [CONTRIBUTING](CONTRIBUTING.md#security-issue-notifications) for more information.

## License

This sample code is licensed under the MIT-0 License. See the [LICENSE](LICENSE) file.
