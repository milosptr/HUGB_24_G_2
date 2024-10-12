import unittest
from unittest.mock import patch
import requests
from src.app.business.GeoService import GeoService
from src.app.exceptions.GeoServiceException import GeoServiceError

class TestGeoServiceMock(unittest.TestCase):

    @patch('requests.get')  # Mock the requests.get call
    def test_get_location_by_country_zip_mocked(self, mock_get):
        """Test GeoService with a mocked API call."""
        # Mock the API response data
        mock_response = {
            'results': [
                {
                    'country': 'Iceland',
                    'postcode': '105',
                    'city': 'Reykjavik',
                    'formatted': '105 Reykjavik, Iceland'
                }
            ]
        }
        # Mock the response behavior
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = mock_response

        service = GeoService()  # No real API key needed
        result = service.get_location_by_country_zip(country="Iceland", postal_code="105")

        # Assert that the mocked response is used
        self.assertIn('results', result)
        self.assertEqual(result['results'][0]['postcode'], '105')

    @patch('requests.get')  # Mock the requests.get call
    def test_get_location_by_country_zip_error(self, mock_get):
        """Test GeoService handling API error."""
        mock_get.return_value.status_code = 500
        mock_get.return_value.raise_for_status.side_effect = requests.exceptions.HTTPError("Server error")

        service = GeoService()

        with self.assertRaises(GeoServiceError):
            service.get_location_by_country_zip(country="Iceland", postal_code="105")

if __name__ == '__main__':
    unittest.main()
