import unittest
from unittest.mock import patch
from src.app.business.GeoService import GeoService
from src.app.exceptions.GeoServiceException import GeoServiceError

class TestGeoServiceMocked(unittest.TestCase):

    @patch('requests.get')
    def test_get_location_by_country_zip_success(self, mock_get):
        """Test successful location fetch using country and postal code with mocked API."""
        mock_response = {
            'features': [
                {
                    'properties': {
                        'country': 'Iceland',
                        'postcode': '105',
                        'city': 'Reykjavik'
                    }
                }
            ]
        }
        mock_get.return_value.json.return_value = mock_response
        mock_get.return_value.raise_for_status.return_value = None

        service = GeoService()
        result = service.get_location_by_country_zip(country='Iceland', postal_code='105')
        self.assertIn('features', result)

    @patch('requests.get')
    def test_get_location_by_country_zip_no_matches(self, mock_get):
        """Test when no matches are found for country and postal code."""
        mock_response = {'features': []}
        mock_get.return_value.json.return_value = mock_response
        mock_get.return_value.raise_for_status.return_value = None

        service = GeoService()
        with self.assertRaises(GeoServiceError):
            service.get_location_by_country_zip(country='Iceland', postal_code='9999')

if __name__ == '__main__':
    unittest.main()