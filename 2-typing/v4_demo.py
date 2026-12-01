# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

"""Invoke an AWS Lambda function with the new SDK, with the same bugs as boto3_demo.py.

The type checker flags both bugs before the code runs.
"""

from aws_sdk_lambda import LambdaClient, LambdaConfig
from aws_sdk_lambda.models import InvokeInput

REGION = "us-west-2"

config = LambdaConfig.resolve(region=REGION)
with LambdaClient(config=config) as client:
    request = InvokeInput(function_name=123)
    response = client.invoke(request)
    print(response.unknown)
