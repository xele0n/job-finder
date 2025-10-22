"""
Google Places API integration for LocalBiz Connect Pro
Handles business discovery and data retrieval
"""

import googlemaps
import os
from typing import List, Dict, Optional
from dotenv import load_dotenv

load_dotenv()


class PlacesAPI:
    def __init__(self):
        api_key = os.getenv('GOOGLE_MAPS_API_KEY')
        if not api_key:
            raise ValueError("GOOGLE_MAPS_API_KEY not found in environment variables")
        
        self.client = googlemaps.Client(key=api_key)
    
    def search_businesses(
        self, 
        location: str, 
        business_type: str = "business",
        radius: int = 5000,
        max_results: int = 20
    ) -> List[Dict]:
        """
        Search for businesses in a specific location
        
        Args:
            location: City/town name (e.g., "Taunton, UK")
            business_type: Type of business (e.g., "restaurant", "plumber", "dentist")
            radius: Search radius in meters (default 5000m = 5km)
            max_results: Maximum number of results to return
        
        Returns:
            List of business dictionaries with extracted data
        """
        try:
            # Geocode the location first
            geocode_result = self.client.geocode(location)
            if not geocode_result:
                return []
            
            location_coords = geocode_result[0]['geometry']['location']
            
            # Search for places
            places_result = self.client.places_nearby(
                location=location_coords,
                radius=radius,
                type=business_type
            )
            
            businesses = []
            
            # Extract business data
            for place in places_result.get('results', [])[:max_results]:
                business = self._extract_business_data(place, location)
                businesses.append(business)
            
            return businesses
            
        except Exception as e:
            print(f"Error searching businesses: {e}")
            return []
    
    def get_place_details(self, place_id: str) -> Optional[Dict]:
        """Get detailed information about a specific place"""
        try:
            result = self.client.place(place_id)
            return result.get('result')
        except Exception as e:
            print(f"Error getting place details: {e}")
            return None
    
    def _extract_business_data(self, place: Dict, location: str) -> Dict:
        """Extract relevant business data from Google Places result"""
        
        # Get place details for more information
        place_id = place.get('place_id')
        details = None
        if place_id:
            try:
                details_result = self.client.place(place_id, fields=[
                    'name', 'formatted_address', 'formatted_phone_number',
                    'website', 'rating', 'user_ratings_total', 'business_status'
                ])
                details = details_result.get('result', {})
            except:
                pass
        
        # Build business data dictionary
        business_data = {
            'place_id': place_id,
            'name': place.get('name', 'Unknown'),
            'address': (details.get('formatted_address') if details 
                       else place.get('vicinity', 'N/A')),
            'location': location,
            'business_type': ', '.join(place.get('types', [])[:3]),
            'rating': place.get('rating'),
            'user_ratings_total': place.get('user_ratings_total', 0),
            'business_status': place.get('business_status', 'OPERATIONAL'),
        }
        
        # Add website and phone if available from details
        if details:
            business_data['website'] = details.get('website')
            business_data['phone'] = details.get('formatted_phone_number')
        else:
            business_data['website'] = None
            business_data['phone'] = None
        
        # Set initial website status
        if not business_data['website']:
            business_data['website_status'] = 'No Website'
            business_data['health_score'] = 0
            business_data['flags'] = []
        
        return business_data
    
    def search_multiple_types(
        self,
        location: str,
        business_types: List[str],
        radius: int = 5000,
        max_per_type: int = 10
    ) -> List[Dict]:
        """
        Search for multiple business types in one location
        
        Args:
            location: City/town name
            business_types: List of business types to search
            radius: Search radius in meters
            max_per_type: Max results per business type
        
        Returns:
            Combined list of all businesses found
        """
        all_businesses = []
        seen_place_ids = set()
        
        for biz_type in business_types:
            businesses = self.search_businesses(
                location=location,
                business_type=biz_type,
                radius=radius,
                max_results=max_per_type
            )
            
            # Avoid duplicates
            for business in businesses:
                place_id = business.get('place_id')
                if place_id and place_id not in seen_place_ids:
                    seen_place_ids.add(place_id)
                    all_businesses.append(business)
        
        return all_businesses


# Common business type mappings for user-friendly selection
BUSINESS_TYPES = {
    'restaurant': 'restaurant',
    'cafe': 'cafe',
    'bar': 'bar',
    'plumber': 'plumber',
    'electrician': 'electrician',
    'dentist': 'dentist',
    'lawyer': 'lawyer',
    'accountant': 'accounting',
    'real_estate': 'real_estate_agency',
    'hair_salon': 'hair_care',
    'gym': 'gym',
    'spa': 'spa',
    'florist': 'florist',
    'bakery': 'bakery',
    'general': 'establishment'
}

