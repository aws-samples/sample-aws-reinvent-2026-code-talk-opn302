# Streaming chat with Amazon Bedrock

A terminal chat app that streams Claude's replies from Amazon Bedrock with the
`converse_stream` operation. The app is built with
[Textual](https://textual.textualize.io), which runs on asyncio, so the async
client streams each reply while the UI stays responsive.

Event stream operations are available only on the async client.

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.12 or later
- AWS credentials. For setup options, see
  [Authenticating with AWS](https://docs.aws.amazon.com/sdk-for-python/v4/guide/getting-started-authentication.html)
  in the AWS SDK for Python v4 developer guide.
- Access to an Anthropic Claude model in Amazon Bedrock. For details, see
  [Access Amazon Bedrock foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html).
- The example uses the `us-west-2` AWS Region. To use another Region, set
  `AWS_REGION`, for example `export AWS_REGION=us-east-1`.
- By default, the app uses Claude Opus 5.5
  (`global.anthropic.claude-opus-5-5`). To use a different model, set
  `BEDROCK_MODEL_ID` to its model ID or inference profile ID.

## Setup

The script declares its dependencies inline
([PEP 723](https://peps.python.org/pep-0723/)), so `uv run` installs them. It
uses the pinned versions in `chat.py.lock`. You don't need a setup step.

## Run the example

```sh
uv run chat.py
```

Type a message and press `Enter`. To clear the conversation, press `Ctrl+L`.
To quit, press `Ctrl+C`.
