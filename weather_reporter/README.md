# Weather Reporter

A Python script that fetches the current weather conditions for Bengaluru using the Google Weather API and sends a summary report via Gmail SMTP.

## Prerequisites

- Python 3.x
- A Google Cloud Project with the Weather API enabled and an API key.
- A Gmail account with "App Passwords" enabled for SMTP access.

## Installation

1. Navigate to the `weather_reporter` directory.
2. Install the required `requests` library:
   ```bash
   pip install requests
   ```

## Setup Environment Variables

Before running the script, you must set the following environment variables:

- `GOOGLE_MAPS_API_KEY`: Your Google Cloud API key.
- `SMTP_USER`: Your Gmail email address.
- `SMTP_PASSWORD`: Your Gmail App Password.
- `RECIPIENT_EMAIL`: The email address where the report should be sent.

Optional variables:
- `SMTP_SERVER`: Default is `smtp.gmail.com`.
- `SMTP_PORT`: Default is `587`.

Example (Linux/macOS):
```bash
export GOOGLE_MAPS_API_KEY='your_api_key'
export SMTP_USER='your_email@gmail.com'
export SMTP_PASSWORD='your_app_password'
export RECIPIENT_EMAIL='recipient@example.com'
```

Example (Windows PowerShell):
```powershell
$env:GOOGLE_MAPS_API_KEY='your_api_key'
$env:SMTP_USER='your_email@gmail.com'
$env:SMTP_PASSWORD='your_app_password'
$env:RECIPIENT_EMAIL='recipient@example.com'
```

## Running the Script

```bash
python weather_report.py
```

## Features

- Fetches real-time weather data for Bengaluru.
- Extracts description, temperature, feels-like temperature, humidity, and wind speed.
- Sends a formatted summary via email.
- Provides friendly success and error messages.
