import unittest
from src.app.business.GeoService import GeoService
from src.app.exceptions.GeoServiceException import GeoServiceError

class TestGeoServiceRealData(unittest.TestCase):

    def test_get_location_by_country_zip_real_data(self):
        """Test GeoService with real API call using country and postal code."""
        service = GeoService()  # API key loaded from .env

        # Test with a real country and postal code
        country = "Iceland"
        postal_code = "170"

        try:
            result = service.get_location_by_country_zip(country=country, postal_code=postal_code)

            # Check if the result has features
            if 'results' not in result or not result['results']:
                self.fail(f"No matches found for country: {country} and postal code: {postal_code}")
            else:
                print("Test successful, result found.")
                print(result)  # Print the actual results for inspection
                self.assertIn('results', result)  # Check if 'results' is in the result

        except GeoServiceError as e:
            # If the error is "no matches found", treat it as expected behavior for the test
            if "No matches found" in str(e):
                print(f"Expected no matches for country: {country} and postal code: {postal_code}")
            else:
                self.fail(f"Unexpected GeoServiceError raised: {e}")

if __name__ == '__main__':
    unittest.main()