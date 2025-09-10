# Geolocation utilities for the Facial Authenticated Attendance System

from geopy.geocoders import Nominatim
from geopy.distance import geodesic

class GeoUtils:
    def __init__(self):
        self.geolocator = Nominatim(user_agent="geoapiExercises")

    def get_location(self, latitude, longitude):
        """Get the location details from latitude and longitude."""
        location = self.geolocator.reverse((latitude, longitude), exactly_one=True)
        return location.address if location else None

    def calculate_distance(self, coords_1, coords_2):
        """Calculate the distance between two coordinates."""
        return geodesic(coords_1, coords_2).kilometers

    def is_within_radius(self, center_coords, target_coords, radius):
        """Check if the target coordinates are within the specified radius from the center coordinates."""
        distance = self.calculate_distance(center_coords, target_coords)
        return distance <= radius