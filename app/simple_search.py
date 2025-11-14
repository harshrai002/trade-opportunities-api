import requests
import json
from typing import Dict


class SimpleMarketDataCollector:
    def __init__(self):
        pass

    async def search_sector_news(self, sector: str, country: str = "India") -> Dict:
        """Get market data with fallback to mock data"""
        try:
            # Try to get real data first
            return await self._get_real_data(sector, country)
        except Exception as e:
            print(f"Real search failed: {e}, using mock data")
            return self._get_mock_data(sector, country)

    async def _get_real_data(self, sector: str, country: str) -> Dict:
        """Try to get real market data"""
        # We'll implement this properly after basic API works
        return self._get_mock_data(sector, country)

    def _get_mock_data(self, sector: str, country: str) -> Dict:
        """Return realistic mock data for testing"""
        return {
            "news": [
                {
                    "title": f"Growing Opportunities in {sector.title()} Sector",
                    "body": f"The {sector} sector in {country} is showing strong growth potential with new government initiatives and increased foreign investments.",
                    "date": "2024-01-15",
                    "source": "Business Standard"
                },
                {
                    "title": f"{sector.title()} Industry Trends Analysis",
                    "body": f"Market analysis reveals emerging opportunities in {sector} with focus on innovation and sustainability.",
                    "date": "2024-01-14",
                    "source": "Economic Times"
                }
            ],
            "articles": [
                {
                    "title": f"Investment Outlook for {sector.title()} in {country}",
                    "body": f"Comprehensive analysis of trade and investment opportunities in the {sector} sector.",
                    "source": "Market Research Report"
                }
            ],
            "market_trends": {
                "growth_rate": "12% YoY",
                "key_opportunities": ["Export potential", "Technology adoption", "Government subsidies"],
                "challenges": ["Regulatory changes", "Competition", "Supply chain issues"]
            }
        }


# Singleton instance
market_collector = SimpleMarketDataCollector()