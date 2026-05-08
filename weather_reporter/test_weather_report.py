import unittest
from unittest.mock import patch, MagicMock
import os
import sys

# Add the current directory to sys.path so we can import weather_report
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from weather_report import extract_weather_info, get_weather_data, send_email

class TestWeatherReporter(unittest.TestCase):

    def test_extract_weather_info(self):
        mock_data = {
            "weatherCondition": {"description": {"text": "Sunny"}},
            "temperature": {"degrees": 25, "unit": "CELSIUS"},
            "feelsLikeTemperature": {"degrees": 26, "unit": "CELSIUS"},
            "relativeHumidity": 50,
            "wind": {"speed": {"value": 10, "unit": "KM_PER_HOUR"}}
        }

        expected_summary = (
            "Weather Summary for Bengaluru:\n"
            "Description: Sunny\n"
            "Temperature: 25 CELSIUS\n"
            "Feels-like Temperature: 26 CELSIUS\n"
            "Humidity: 50%\n"
            "Wind Speed: 10 KM_PER_HOUR\n"
        )

        summary = extract_weather_info(mock_data)
        self.assertEqual(summary, expected_summary)

    def test_extract_weather_info_missing_data(self):
        mock_data = {}
        summary = extract_weather_info(mock_data)

        expected_summary = (
            "Weather Summary for Bengaluru:\n"
            "Description: N/A\n"
            "Temperature: N/A \n"
            "Feels-like Temperature: N/A \n"
            "Humidity: N/A%\n"
            "Wind Speed: N/A \n"
        )
        self.assertEqual(summary, expected_summary)

    @patch('requests.get')
    def test_get_weather_data_success(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"weather": "data"}
        mock_get.return_value = mock_response

        data = get_weather_data("fake_api_key")
        self.assertEqual(data, {"weather": "data"})

    @patch('smtplib.SMTP')
    def test_send_email_success(self, mock_smtp):
        mock_server = MagicMock()
        mock_smtp.return_value = mock_server

        smtp_settings = {
            'server': 'smtp.gmail.com',
            'port': 587,
            'user': 'user@gmail.com',
            'password': 'password',
            'recipient': 'recipient@example.com'
        }

        result = send_email("Test Summary", smtp_settings)
        self.assertTrue(result)
        mock_server.starttls.assert_called_once()
        mock_server.login.assert_called_once_with('user@gmail.com', 'password')
        mock_server.send_message.assert_called_once()
        mock_server.quit.assert_called_once()

if __name__ == '__main__':
    unittest.main()
