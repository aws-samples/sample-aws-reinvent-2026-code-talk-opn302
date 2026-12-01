# Static typing

The AWS SDK for Python v4 ships type hints for every client, input, and output
(`py.typed`). A type checker can catch bad inputs and outputs before the code
runs. These examples call AWS Lambda to compare the AWS SDK for Python (Boto3)
with the new SDK.

Both scripts contain the same two intentional bugs. Don't fix them, because
they're what the demo shows:

- The function name is an `int`, not a `str`.
- The code reads a response field that doesn't exist.

The type checker doesn't run the code, so you don't need AWS credentials.

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.12 or later

## Setup

```sh
uv sync
```

## Run the examples

The following table lists the examples in the order to run them.

| File | What it shows |
|---|---|
| `boto3_demo.py` | Boto3 builds its client at runtime, so the type checker can't see these bugs. |
| `v4_demo.py` | The type checker flags both bugs. |

```sh
uv run ty check boto3_demo.py
uv run ty check v4_demo.py
```

To show the errors inline, open this directory in VS Code.
`.vscode/settings.json` points at the local `.venv` and sets larger font sizes
for presenting.
