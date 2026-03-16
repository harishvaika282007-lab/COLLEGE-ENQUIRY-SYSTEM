"""
Google Search Integration Module
Integrates Google Custom Search API for fetching college information
"""

import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class GoogleSearchAPI:
    """Manages Google Custom Search API calls"""
    
    def __init__(self):
        """Initialize with API credentials from .env"""
        self.api_key = os.getenv('GOOGLE_API_KEY')
        self.search_engine_id = os.getenv('GOOGLE_SEARCH_ENGINE_ID', '')
        self.base_url = 'https://www.googleapis.com/customsearch/v1'
        
        if not self.api_key:
            print("WARNING: GOOGLE_API_KEY not configured in .env file")
    
    def search(self, query, num_results=5):
        """
        Perform a Google search for college information
        
        Args:
            query (str): Search query (e.g., "Sri Eshwar College placements")
            num_results (int): Number of results to return (max 10)
        
        Returns:
            list: Search results with title and snippet
        """
        try:
            if not self.api_key:
                return self._get_mock_results(query)
            
            params = {
                'key': self.api_key,
                'q': query,
                'num': min(num_results, 10),  # API limit is 10 per request
                'siteRestrict': 'false'
            }
            
            # Add search engine ID if configured
            if self.search_engine_id:
                params['cx'] = self.search_engine_id
            
            response = requests.get(self.base_url, params=params, timeout=5)
            response.raise_for_status()
            
            data = response.json()
            results = []
            
            if 'items' in data:
                for item in data['items'][:num_results]:
                    results.append({
                        'title': item.get('title', ''),
                        'link': item.get('link', ''),
                        'snippet': item.get('snippet', ''),
                        'source': 'Google Search'
                    })
            
            return results
        
        except requests.exceptions.RequestException as e:
            print(f"Search error: {str(e)}")
            return self._get_mock_results(query)
        except Exception as e:
            print(f"API error: {str(e)}")
            return []
    
    def _get_mock_results(self, query):
        """Return mock results for testing/development"""
        mock_data = {
            'placements': [
                {
                    'title': 'Sri Eshwar College - Placements',
                    'snippet': '90%+ placement rate. Average package 10 LPA. Top recruiters: TCS, Infosys, Wipro.',
                    'source': 'Mock Data'
                }
            ],
            'fees': [
                {
                    'title': 'SECE Fee Structure',
                    'snippet': 'Total fees for 4 years: 1,72,000. Hostel: 40,000/year.',
                    'source': 'Mock Data'
                }
            ],
            'admission': [
                {
                    'title': 'SECE Admission Process',
                    'snippet': 'B.Tech through TNEA counselling. JEE Main score required.',
                    'source': 'Mock Data'
                }
            ]
        }
        
        # Return relevant mock data based on query keywords
        for key, value in mock_data.items():
            if key.lower() in query.lower():
                return value
        
        return []


class CollegeSearchHelper:
    """Helper class for college-specific searches"""
    
    def __init__(self):
        """Initialize search helper"""
        self.search_api = GoogleSearchAPI()
        self.college_name = "Sri Eshwar College of Engineering"
    
    def search_college_info(self, topic):
        """
        Search for specific college information
        
        Args:
            topic (str): Topic to search (e.g., 'placements', 'fees', 'admissions')
        
        Returns:
            list: Search results for the topic
        """
        query = f"{self.college_name} {topic}"
        return self.search_api.search(query, num_results=3)
    
    def search_rankings(self):
        """Search for college rankings"""
        return self.search_college_info("NIRF ranking 2024")
    
    def search_placements(self):
        """Search for placement information"""
        return self.search_college_info("placements package")
    
    def search_fees(self):
        """Search for fee structure"""
        return self.search_college_info("fee structure")
    
    def search_admissions(self):
        """Search for admission process"""
        return self.search_college_info("admission process eligibility")


def get_online_college_info(topic):
    """
    Main function to fetch college information from Google
    
    Args:
        topic (str): Information topic to search
    
    Returns:
        dict: Formatted college information
    """
    helper = CollegeSearchHelper()
    results = helper.search_college_info(topic)
    
    formatted_info = {
        'topic': topic,
        'college': 'Sri Eshwar College of Engineering',
        'results': results,
        'count': len(results),
        'source': 'Google Search + FAQ Database'
    }
    
    return formatted_info


if __name__ == '__main__':
    # Test the Google Search integration
    print("Testing Google Search Integration...\n")
    
    api = GoogleSearchAPI()
    print(f"API Key configured: {bool(api.api_key)}")
    
    # Test searches
    test_topics = ['placements', 'fees', 'admission']
    
    helper = CollegeSearchHelper()
    for topic in test_topics:
        print(f"\nSearching: {topic}")
        results = helper.search_college_info(topic)
        print(f"Found {len(results)} results:")
        for i, result in enumerate(results[:2], 1):
            print(f"  {i}. {result.get('title', 'N/A')[:60]}")
