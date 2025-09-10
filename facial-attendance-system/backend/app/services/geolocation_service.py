from fastapi import HTTPException
from pydantic import BaseModel
import requests

class GeolocationData(BaseModel):
    latitude: float
    longitude: float

class GeolocationService:
    @staticmethod
    def verify_location(geolocation_data: GeolocationData, allowed_area: dict) -> bool:
        """
        Verify if the provided geolocation data is within the allowed area.
        
        :param geolocation_data: The geolocation data containing latitude and longitude.
        :param allowed_area: A dictionary defining the allowed area with boundaries.
        :return: True if the location is within the allowed area, False otherwise.
        """
        lat = geolocation_data.latitude
        lon = geolocation_data.longitude
        
        # Simple bounding box check
        if (allowed_area['southwest']['lat'] <= lat <= allowed_area['northeast']['lat'] and
            allowed_area['southwest']['lng'] <= lon <= allowed_area['northeast']['lng']):
            return True
        return False

    @staticmethod
    def get_location_info(ip_address: str) -> dict:
        """
        Get location information based on the IP address.
        
        :param ip_address: The IP address to get location information for.
        :return: A dictionary containing location information.
        """
        response = requests.get(f"https://ipapi.co/{ip_address}/json/")
        if response.status_code != 200:
            raise HTTPException(status_code=response.status_code, detail="Location information could not be retrieved.")
        return response.json()