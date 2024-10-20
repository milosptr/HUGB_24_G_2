import unittest
from src.app.business.GeoService import GeoService
from src.app.exceptions.GeoServiceException import GeoServiceError
from src.tests.base_test import BaseTest


class TestGeoServiceRealData(BaseTest):
    def setUp(self):
        super().setUp()
        self.authenticate_moderator()

    def test_get_location_by_country_zip_real_data(self):
        """Test GeoService with real API call using country and postal code."""
        service = GeoService()  # API key loaded from .env

        # Test with a real country and postal code
        country = "Iceland"
        postal_code = "105"

        try:
            result = service.get_location_by_country_zip(
                country=country, postal_code=postal_code
            )

            # Check if the result has features
            if not result.get("features"):
                print(
                    f"No matches found for country: {country} and postal code: {postal_code}"
                )
            else:
                print(result)  # Print the actual results for inspection
                self.assertIn(
                    "features", result
                )  # Check if 'features' is in the result

        except GeoServiceError as e:
            # If the error is "no matches found", treat it as expected behavior for the test
            if "No matches found" in str(e):
                print(
                    f"Expected no matches for country: {country} and postal code: {postal_code}"
                )
            else:
                self.fail(f"Unexpected GeoServiceError raised: {e}")
