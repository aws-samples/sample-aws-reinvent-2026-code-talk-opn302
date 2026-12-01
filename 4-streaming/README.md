# Bidirectional streaming

Some AWS services stream data both ways over one connection. This example uses
Amazon Transcribe Streaming to send audio from your microphone and print the
transcript as it arrives. Sending and receiving run at the same time with
`asyncio.gather`.

Event stream operations are available only on the async client.

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.12 or later
- AWS credentials. For setup options, see
  [Authenticating with AWS](https://docs.aws.amazon.com/sdk-for-python/v4/guide/getting-started-authentication.html)
  in the AWS SDK for Python v4 developer guide.
- A working microphone
- The example uses the `us-west-2` AWS Region. To use another Region, set
  `AWS_REGION`, for example `export AWS_REGION=us-east-1`.

## Setup

The script declares its dependencies inline
([PEP 723](https://peps.python.org/pep-0723/)), so `uv run` installs them. It
uses the pinned versions in `simple_mic.py.lock`. You don't need a setup step.

## Run the example

```sh
uv run simple_mic.py
```

Start talking. To stop, press `Ctrl+C`.
