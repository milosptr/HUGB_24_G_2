import os
from dotenv import load_dotenv
import requests
from src.app.exceptions.GeoServiceException import GeoServiceError

# Load environment variables from .env file
load_dotenv()


class GeoService:
    """
    Service class for interacting with the Geoapify Geocoding API.

    This class provides methods for fetching location data based on country and postal code.
    It uses the Geoapify API to return location information such as latitude, longitude, and
    other geographic details.
    """

    def __init__(self, api_key=None):
        """
        Initializes the GeoService with an API key.

        The API key is required to authenticate requests to the Geoapify Geocoding API.
        If no API key is provided, it will attempt to load the API key from an environment variable.

        Args:
            api_key (str, optional): The API key for accessing the Geoapify API.
                                      If not provided, the 'API_KEY' environment variable will be used.
        """
        # Load the API key from environment variables or use the provided key
        self.api_key = api_key or os.getenv("API_KEY")
        self.base_url = "https://api.geoapify.com/v1/geocode/search"

    def get_location_by_country_zip(self, country=None, postal_code=None) -> dict:
        """
        Fetches location data based on country and postal code using the Geoapify Geocoding API.

        This method sends a request to the Geoapify API to retrieve geographic information
        filtered by country and postal code. The API returns data such as latitude, longitude,
        and other location details.

        Args:
            country (str): The name or ISO code of the country to search by.
            postal_code (str): The postal code to search by.

        Returns:
            dict: A dictionary containing the location data returned by the Geoapify API.

        Raises:
            ValueError: If either the country or postal code is missing.
            GeoServiceError: If there is an issue with the API request or if no matches are found.
        """
        if not country or not postal_code:
            raise ValueError("Both country and postal code must be provided")

        try:
            # Prepare the query parameters for the API request
            query_params = {
                "apiKey": self.api_key,
                "postcode": postal_code,  # Postal code
                "country": country,  # Country name or ISO code
                "format": "json",  # Return response in JSON format
            }

            # Send the GET request to the Geoapify API
            response = requests.get(self.base_url, params=query_params, timeout=10)
            response.raise_for_status()  # Raise an exception for HTTP errors

            # Parse the JSON response
            data = response.json()

            # Ensure the response contains valid location data
            if "features" not in data or not data["features"]:
                raise GeoServiceError(
                    f"No matches found for country: {country} and postal code: {postal_code}"
                )

            return data

        except requests.exceptions.RequestException as e:
            # Handle and raise custom errors in case of network or API issues
            raise GeoServiceError(f"Error fetching location data: {str(e)}")
