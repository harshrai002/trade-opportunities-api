from duckduckgo_search import DDGS
import asyncio
from typing import List, Dict


class MarketDataCollector:
    def __init__(self):
        self.ddgs = DDGS()

    async def search_sector_news(self, sector: str, country: str = "India") -> List[Dict]:
        """Search for current market data and news about the sector"""
        try:
            search_query = f"{sector} sector market news trends opportunities {country}"

            # Get news results
            news_results = self.ddgs.news(
                keywords=search_query,
                region="in-en",
                max_results=10
            )

            # Get text results for additional context
            text_results = self.ddgs.text(
                keywords=search_query,
                region="in-en",
                max_results=5
            )

            return {
                "news": list(news_results),
                "articles": list(text_results)
            }

        except Exception as e:
            print(f"Search error: {e}")
            return {"news": [], "articles": []}


# Singleton instance
market_collector = MarketDataCollector()