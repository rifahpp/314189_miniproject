import os
import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import sys

def get_weather_data(api_key):
    """Fetches weather data for Bengaluru using Google Weather API."""
    # Bengaluru coordinates
    lat = 12.9716
    lon = 77.5946
    url = f"https://weather.googleapis.com/v1/currentConditions:lookup?key={api_key}&location.latitude={lat}&location.longitude={lon}"

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None

def extract_weather_info(data):
    """Extracts required weather information from the API response."""
    try:
        weather_desc = data.get('weatherCondition', {}).get('description', {}).get('text', 'N/A')
        temp = data.get('temperature', {}).get('degrees', 'N/A')
        temp_unit = data.get('temperature', {}).get('unit', '')
        feels_like = data.get('feelsLikeTemperature', {}).get('degrees', 'N/A')
        feels_like_unit = data.get('feelsLikeTemperature', {}).get('unit', '')
        humidity = data.get('relativeHumidity', 'N/A')
        wind_speed = data.get('wind', {}).get('speed', {}).get('value', 'N/A')
        wind_unit = data.get('wind', {}).get('speed', {}).get('unit', '')

        summary = (
            f"Weather Summary for Bengaluru:\n"
            f"Description: {weather_desc}\n"
            f"Temperature: {temp} {temp_unit}\n"
            f"Feels-like Temperature: {feels_like} {feels_like_unit}\n"
            f"Humidity: {humidity}%\n"
            f"Wind Speed: {wind_speed} {wind_unit}\n"
        )
        return summary
    except Exception as e:
        print(f"Error extracting weather information: {e}")
        return None

def send_email(summary, smtp_settings):
    """Sends the weather summary via email using SMTP."""
    try:
        msg = MIMEMultipart()
        msg['From'] = smtp_settings['user']
        msg['To'] = smtp_settings['recipient']
        msg['Subject'] = "Current Weather Report for Bengaluru"

        msg.attach(MIMEText(summary, 'plain'))

        server = smtplib.SMTP(smtp_settings['server'], smtp_settings['port'])
        server.starttls()
        server.login(smtp_settings['user'], smtp_settings['password'])
        server.send_message(msg)
        server.quit()
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

def main():
    # Load environment variables
    api_key = os.environ.get('GOOGLE_MAPS_API_KEY')
    smtp_server = os.environ.get('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = int(os.environ.get('SMTP_PORT', 587))
    smtp_user = os.environ.get('SMTP_USER')
    smtp_password = os.environ.get('SMTP_PASSWORD')
    recipient_email = os.environ.get('RECIPIENT_EMAIL')

    if not all([api_key, smtp_user, smtp_password, recipient_email]):
        print("Error: Missing required environment variables.")
        print("Required: GOOGLE_MAPS_API_KEY, SMTP_USER, SMTP_PASSWORD, RECIPIENT_EMAIL")
        sys.exit(1)

    smtp_settings = {
        'server': smtp_server,
        'port': smtp_port,
        'user': smtp_user,
        'password': smtp_password,
        'recipient': recipient_email
    }

    print("Fetching weather data for Bengaluru...")
    weather_data = get_weather_data(api_key)

    if weather_data:
        summary = extract_weather_info(weather_data)
        if summary:
            print("Weather summary generated:")
            print("-" * 30)
            print(summary)
            print("-" * 30)

            print("Sending email...")
            if send_email(summary, smtp_settings):
                print("Success! The weather report has been sent.")
            else:
                print("Failed to send the weather report email.")
        else:
            print("Failed to extract weather information.")
    else:
        print("Failed to fetch weather data.")

if __name__ == "__main__":
    main()
