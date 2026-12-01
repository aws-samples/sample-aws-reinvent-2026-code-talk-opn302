# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: MIT-0

"""A tiny local WeatherService for app.py to call.

It speaks the restJson1 protocol from model/weather.smithy, with made-up
forecasts. It listens on 127.0.0.1 only.
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import unquote

HOST = "127.0.0.1"
PORT = 8000

FORECASTS = {
    "Seattle": {"temperature": 54.5, "conditions": "Rain"},
    "Las Vegas": {"temperature": 64.5, "conditions": "Sunny"},
}


class WeatherHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        prefix = "/forecast/"
        if not self.path.startswith(prefix):
            self.send_json(404, {"message": "Unknown route"}, "UnknownOperation")
            return

        city = unquote(self.path.removeprefix(prefix))
        print(f"GET {self.path}", flush=True)
        forecast = FORECASTS.get(city)
        if forecast is None:
            self.send_json(404, {"message": f"No forecast for {city}"}, "CityNotFound")
        else:
            self.send_json(200, forecast)

    def send_json(self, status: int, body: dict, error_type: str | None = None) -> None:
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        # restJson1 clients read the modeled error name from this header.
        if error_type:
            self.send_header("X-Amzn-ErrorType", error_type)
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format: str, *args: object) -> None:
        pass  # Print our own one-line log in do_GET instead.


if __name__ == "__main__":
    print(f"WeatherService listening on http://{HOST}:{PORT}", flush=True)
    HTTPServer((HOST, PORT), WeatherHandler).serve_forever()
