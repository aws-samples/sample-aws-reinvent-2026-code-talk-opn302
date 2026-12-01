$version: "2.0"

namespace example.weather

use aws.protocols#restJson1

/// Provides weather forecasts for cities.
@restJson1
service WeatherService {
    version: "2026-12-01"
    operations: [GetForecast]
}

/// Gets the current forecast for a city.
@readonly
@http(method: "GET", uri: "/forecast/{city}")
operation GetForecast {
    input := {
        /// The name of the city, such as Seattle.
        @required
        @httpLabel
        city: String
    }

    output := {
        /// The temperature, in degrees Fahrenheit.
        temperature: Float

        /// A short description, such as Rain.
        conditions: String
    }

    errors: [CityNotFound]
}

/// The service has no forecast for the city.
@error("client")
@httpError(404)
structure CityNotFound {
    message: String
}
