# Generate a client from a Smithy model

Every AWS service client in the AWS SDK for Python v4 is generated from a
[Smithy](https://smithy.io) model. You can run the same generator on your own
service. This demo models a small weather service, generates a Python client
for it, and calls a local copy of the service.

The demo runs only on your computer, so you don't need AWS credentials.

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.12 or later
- Java 17 or later
- [Smithy CLI](https://smithy.io/2.0/guides/smithy-cli/cli_installation.html)
  1.74.1 or later
- Git

## Files

| File | What it is |
|---|---|
| `model/weather.smithy` | The service model: one `GetForecast` operation and one `CityNotFound` error |
| `smithy-build.json` | Tells `smithy build` to run the Python client generator |
| `server.py` | A local weather service on `127.0.0.1:8000`, with made-up forecasts |
| `app.py` | Calls the service with the generated client |

## Setup

The Python client generator isn't published to Maven yet, so build it from
source and install it in your local Maven repository (`~/.m2`). Commit
`d185e3b5` is the one the v0.13.1 AWS service clients were generated from.

```sh
git clone https://github.com/smithy-lang/smithy-python.git
cd smithy-python
git checkout d185e3b5b5ef2e24661a6256be721101631bdcb2
cd codegen
./gradlew publishToMavenLocal
```

## Run the demo

Run the following commands from the `5-codegen` directory.

### Step 1: Generate the client

```sh
smithy build
```

The generated package is in `build/smithy/client/python-client-codegen/`. It
has a sync client and an async client, typed models, and tests, laid out like
every AWS service package:

```text
src/weather/
├── __init__.py   # Exports WeatherService, AsyncWeatherService, and configs
├── aio/          # The async client and config
├── client.py     # The sync client
├── config.py
├── models.py
├── models.pyi    # Types your editor and type checker read
└── py.typed
```

> [!NOTE]
> If the `python3` on your `PATH` is older than 3.12, `smithy build` warns that
> it's skipping formatting and type checking. The client still works.

### Step 2: Install the client

```sh
uv sync
```

This installs the generated package and the same runtime packages that AWS
clients use (`smithy-core`, `smithy-http`, `smithy-aws-core`, and
`smithy-json`).

### Step 3: Use the client

In one terminal, start the local service:

```sh
uv run server.py
```

In a second terminal, run the app:

```sh
uv run app.py
```

The output looks like this:

```text
Seattle: 54.5 °F, Rain
Atlantis: No forecast for Atlantis
```

The second call raises `CityNotFound`, the error from the model, as a Python
exception class. To stop the service, press `Ctrl+C` in the first terminal.

### Optional: Change the model

Add a member to the `GetForecast` output in `model/weather.smithy`, such as
`humidity: Float`. Run `smithy build` again, and the new field appears on the
output type. Run `uv run ty check app.py` to type check the app against it.

## Clean up

To remove the generated client, delete the `build/` directory.
