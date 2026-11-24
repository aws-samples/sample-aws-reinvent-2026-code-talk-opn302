# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

"""Call the local WeatherService with the client generated from its model.

The client works like the AWS clients in the other demos: a with block,
keyword arguments, a typed output, and modeled errors as Python classes.
"""

from weather import Config, WeatherService
from weather.models import CityNotFound

ENDPOINT = "http://127.0.0.1:8000"

config = Config(endpoint_uri=ENDPOINT)
with WeatherService(config=config) as client:
    forecast = client.get_forecast(city="Seattle")
    print(f"Seattle: {forecast.temperature} °C, {forecast.conditions}")

    try:
        client.get_forecast(city="Atlantis")
    except CityNotFound as error:
        print(f"Atlantis: {error.message}")
