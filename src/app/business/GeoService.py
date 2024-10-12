import os
from dotenv import load_dotenv
import requests
from src.app.exceptions.GeoServiceException import GeoServiceError

# Load environment variables from .env file
load_dotenv()

class GeoService:
    def __init__(self, api_key=None):
        # Load API key from .env or use provided key
        self.api_key = api_key if api_key is not None else os.getenv('GEOAPIFY_API_KEY')
        self.base_url = "https://api.geoapify.com/v1/geocode/search"

    def get_location_by_country_zip(self, country=None, postal_code=None):
        """
        Fetches locations based on country and postal code using the Geoapify Geocoding API.

        Parameters:
        country (str): The country name or ISO code to search by.
        postal_code (str): The postal code to search by.

        Returns:
        dict: The location data filtered by country and postal code from the Geoapify API.

        Raises:
        GeoServiceError: If there is an issue with the API request or response.
        """
        if not country or not postal_code:
            raise ValueError("Both country and postal code must be provided")

        try:
            # Prepare the query parameters
            query_params = {
                'apiKey': self.api_key,
                'postcode': postal_code,  # Postal code
                'country': country,       # Country name or ISO code
                'format': 'json'          # Format the response as JSON
            }

            # Make the request to the Geoapify API
            response = requests.get(self.base_url, params=query_params)
            response.raise_for_status()  # Raise an exception for HTTP errors
            data = response.json()

            # Parse the response and return matches
            data = response.json()


            # Check if there are results in the response
            if 'results' in data and data['results']:
                return data
            else:
                raise GeoServiceError(f"No matches found for country: {country} and postal code: {postal_code}")


        except requests.exceptions.RequestException as e:
            # Raise a custom error in case of network issues or bad requests
            raise GeoServiceError(f"Error fetching location data: {str(e)}")