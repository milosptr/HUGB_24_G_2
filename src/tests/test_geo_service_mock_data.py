import unittest
from unittest.mock import patch
from src.app.business.GeoService import GeoService
from src.app.exceptions.GeoServiceException import GeoServiceError
# Create a test class for the GeoService class
class TestGeoServiceMocked(unittest.TestCase):

    @patch('requests.get')
    def test_get_location_by_country_zip_success(self, mock_get):
        """Test successful location fetch using country and postal code with mocked API."""
        mock_response = {
            'results': [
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
        self.assertIn('results', result)

    @patch('requests.get')
    def test_get_location_by_country_zip_no_matches(self, mock_get):
        """Test when no matches are found for country and postal code."""
        mock_response = {'results': []}
        mock_get.return_value.json.return_value = mock_response
        mock_get.return_value.raise_for_status.return_value = None

        service = GeoService()
        with self.assertRaises(GeoServiceError):
            service.get_location_by_country_zip(country='Iceland', postal_code='9999')

    @patch('requests.get')
    def test_get_radius_by_country_zip(self, mock_get) -> None:
        """Test successful geometric data from GeoApify api service"""
        mock_response = {
            'results': [
                {
                    'bbox': {
                        'lat1': 63.937906556144,
                        'lat2': 64.257906556144,
                        'lon1': -22.032114500131,
                        'lon2': -21.712114500131
                    }
                }
            ]
        }

        mock_get.return_value.json.return_value = mock_response
        mock_get.return_value.raise_for_status.return_value = None

        service = GeoService()  # Instantiate the service
        # Result will return latitude, longitude, and radius
        result = service.get_location_radius(country='Iceland', postal_code="105")
        # Finally check if the results are the same as the mock data
        self.assertEqual((63.937906556144 + 64.257906556144) / 2, result[0])
        self.assertEqual((-22.032114500131 + -21.712114500131) / 2, result[1])

    @patch('requests.get')
    def test_get_radius_by_country_zip_no_match(self, mock_get) -> None:
        """Test when no radius is found for country and postal code"""
        # Empty list response
        mock_response = {'results': []}
        mock_get.return_value.json.return_value = mock_response
        mock_get.return_value.raise_for_status.return_value = None

        service = GeoService() # Instantiate the service
        # Should raise an error with an invalid postal code of negative 1
        with self.assertRaises(GeoServiceError):
            service.get_location_radius(country="Iceland", postal_code=-1)

if __name__ == '__main__':
    unittest.main()
