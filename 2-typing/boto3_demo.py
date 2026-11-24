# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

"""Invoke an AWS Lambda function with Boto3, with two intentional bugs.

The function name is an int, and the response key doesn't exist. The type
checker reports neither. Compare with v4_demo.py.
"""

import boto3

REGION = "us-west-2"

client = boto3.client("lambda", region_name=REGION)
response = client.invoke(FunctionName=123)
print(response["Unknown"])
