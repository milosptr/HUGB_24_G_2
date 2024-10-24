import os
from dotenv import load_dotenv
import requests
from src.app.exceptions.GeoServiceException import GeoServiceError

# Load environment variables from .env file
load_dotenv()
#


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
        self.api_key = api_key or os.getenv("MAP_API_KEY")
        self.base_url = "https://api.geoapify.com/v1/geocode/search"
        # Fallback to a default value or raise an error if not set
        if not api_key:
            raise ValueError(f"MAP_API_KEY environment variable is not set {api_key[:4]}")

        # Use the secret key as needed
        print(f"Using secret key: {api_key[:4]}... (truncated for security)")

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
            if 'results' not in data or not data['results']:
                raise GeoServiceError(f"No matches found for country: {country} and postal code: {postal_code}")
            return data

        except requests.exceptions.RequestException as e:
            # Handle and raise custom errors in case of network or API issues
            raise GeoServiceError(f"Error fetching location data: {str(e)}")

    def get_location_radius(self, country, postal_code):
        """
        Fetches the radius and coordinates for a given location using the Geoapify Geocoding API.
        
        Parameters:
        country (str): The country name or ISO code to search by.
        postal_code (str): The postal code to search by.
        
        Returns:
        tuple: A tuple containing latitude, longitude, and radius (in km).
        """
        location_data = self.get_location_by_country_zip(country, postal_code)

        # Assuming 'results' list contains at least two elements
        if 'results' not in location_data or len(location_data['results']) < 2:
            raise GeoServiceError(
                f"No location found for country: {country} and postal code: {postal_code}"
            )

        features = location_data['results'][0]
        bbox = features.get('bbox')

        if not bbox:
            raise GeoServiceError(
                f"Bounding box information not found for country: {country} and postal code: {postal_code}"
        )

        if not bbox:
            raise GeoServiceError(
                f"bbx information missing for country: {country} and postal code: {postal_code}"
            )

        # Calculate central point from the bounding box
        central_lat = (bbox['lat1'] + bbox['lat2']) / 2
        central_lon = (bbox['lon1'] + bbox['lon2']) / 2

        return central_lat, central_lon
