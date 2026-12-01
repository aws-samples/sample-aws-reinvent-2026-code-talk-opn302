# Modularity

The AWS SDK for Python v4 publishes each AWS service client as its own package.
Each package installs only the support it needs, such as the code that reads and
writes its data format (JSON or XML). Credential providers are separate packages
too.

This demo starts from an empty virtual environment and installs packages in
three steps, so you can see exactly what each step adds. It only installs
packages, so you don't need AWS credentials.

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.12 or later

## Setup

Create and activate an empty virtual environment:

```sh
uv venv
source .venv/bin/activate
```

## Step 1: Install one service

```sh
uv pip install aws-sdk-dynamodb
uv pip list | grep -iE "smithy|aws"
```

The list shows the Amazon DynamoDB client, the core SDK packages that every
client uses (`smithy-core`, `smithy-http`, `smithy-aws-core`, and
`aws-sdk-signers`), and `smithy-json`. DynamoDB uses JSON, so no other protocol
support is installed.

## Step 2: Add a credential provider

```sh
uv pip install aws-credentials-sts
```

This adds assume role and web identity credentials to the default credential
chain, with no code changes. It also adds the AWS Security Token Service (AWS STS)
client and `smithy-xml`, because AWS STS uses XML.

To see which credential providers the chain has found, run the following command:

```sh
python -c "from importlib.metadata import entry_points; print(sorted(e.name for e in entry_points(group='smithy_aws_core.identity.chain_providers')))"
```

After this step, the list includes `ProfileAssumeRole`, `ProfileWebIdentity`,
and `WebIdentityTokenEnv`.

## Step 3: Add more services through the meta-package

```sh
uv pip install "aws-sdk-python[bedrock-runtime,sqs]"
```

`aws-sdk-python` is a meta-package. It installs the clients that you name in
brackets, on versions that work together. This command installs the Amazon
Bedrock Runtime client and the Amazon Simple Queue Service (Amazon SQS) client.
The core SDK packages from step 1 are already installed, so only the two new
clients, `aws-sdk-python`, and `smithy-aws-event-stream` are added. The Amazon Bedrock Runtime
client needs event stream support because it streams responses.

## Start over

To repeat the demo from an empty virtual environment, run the following command:

```sh
deactivate; rm -rf .venv && uv venv && source .venv/bin/activate
```
