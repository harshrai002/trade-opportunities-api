from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.security import HTTPBearer
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(
    title="Trade Opportunities API",
    description="Market analysis and trade opportunity insights for Indian sectors",
    version="1.0.0"
)

security = HTTPBearer()

# Import our modules
from app.simple_search import market_collector
from app.auth import verify_token, create_session_token, get_token_stats
from app.rate_limiter import rate_limiter

try:
    from app.gemini_client import gemini_analyzer, GEMINI_AVAILABLE
except Exception as e:
    print(f"❌ Gemini import failed: {e}")
    gemini_analyzer = None
    GEMINI_AVAILABLE = False


@app.get("/")
async def root():
    gemini_status = "available" if GEMINI_AVAILABLE else "not available - using mock data"
    return {
        "message": "Trade Opportunities API is running",
        "status": "Ready for market analysis",
        "gemini_ai": gemini_status,
        "authentication": "Bearer token required for analysis endpoints",
        "endpoints": {
            "POST /get-token": "Get an authentication token",
            "GET /analyze/{sector}": "Get market analysis for any sector (requires auth)",
            "GET /test-gemini": "Test Gemini API connection (requires auth)",
            "GET /status": "Check API status",
            "GET /token-stats": "Check your token usage (requires auth)"
        }
    }


@app.post("/get-token")
async def get_token():
    """Get an authentication token (for demo purposes)"""
    token = create_session_token()
    return {
        "token": token,
        "message": "Use this token in Authorization header as: Bearer {token}",
        "rate_limit": "10 requests per minute",
        "instructions": "Add header: Authorization: Bearer YOUR_TOKEN"
    }


@app.get("/status")
async def status():
    return {
        "api_status": "running",
        "gemini_ai": "available" if GEMINI_AVAILABLE else "not available",
        "search": "available",
        "authentication": "required for analysis endpoints",
        "rate_limiting": "enabled (10 requests/minute)"
    }


@app.get("/token-stats")
async def token_stats(token: str = Depends(verify_token)):
    """Get usage statistics for your token"""
    stats = get_token_stats(token)
    if stats:
        return {
            "token": f"{token[:10]}...",
            "requests_count": stats["requests_count"],
            "created_at": stats["created_at"],
            "last_request": stats["last_request"]
        }
    return {"error": "Token stats not found"}


@app.get("/test-gemini")
async def test_gemini(
        token: str = Depends(verify_token),
        request: Request = None
):
    """Test if Gemini API is working (requires authentication)"""
    # Apply rate limiting
    rate_limiter(request, token)

    if not GEMINI_AVAILABLE or gemini_analyzer is None:
        return {
            "status": "error",
            "message": "Gemini API is not available",
            "solution": "Check your API key and model availability"
        }

    try:
        test_prompt = "Say 'Gemini API is working!' in a creative way."
        response = gemini_analyzer.model.generate_content(test_prompt)
        return {
            "status": "success",
            "message": "Gemini API is connected successfully!",
            "model_used": gemini_analyzer.model_name,
            "response": response.text
        }
    except Exception as e:
        return {
            "status": "error",
            "message": "Gemini API connection failed",
            "error": str(e)
        }


@app.get("/analyze/{sector}")
async def analyze_sector(
        sector: str,
        token: str = Depends(verify_token),
        request: Request = None
):
    """
    Analyze trade opportunities for a specific sector in India (requires authentication)
    """
    # Apply rate limiting
    rate_limiter(request, token)

    # Input validation
    if not sector or len(sector.strip()) < 2:
        raise HTTPException(
            status_code=400,
            detail="Sector name must be at least 2 characters long"
        )

    # Clean sector name
    sector = sector.strip().lower()

    try:
        print(f"🚀 Starting analysis for: {sector} (Token: {token[:10]}...)")

        # Step 1: Collect market data
        market_data = await market_collector.search_sector_news(sector)
        print("✅ Market data collected")

        # Step 2: Analyze with AI or use mock data
        if GEMINI_AVAILABLE and gemini_analyzer is not None:
            analysis_report = await gemini_analyzer.analyze_market_data(sector, market_data)
            data_source = f"AI-powered analysis with {gemini_analyzer.model_name}"
        else:
            # Fallback to mock analysis
            analysis_report = f"""
# {sector.title()} Sector - Market Analysis Report (Mock Data)

## Executive Summary
The {sector} sector in India shows promising growth opportunities. This is a mock report - Gemini AI is currently unavailable.

## Current Market Trends
- Growing demand in domestic and international markets
- Technological advancements driving efficiency
- Government initiatives supporting sector growth

## Trade Opportunities
1. **Export Expansion**: High demand in international markets
2. **Technology Adoption**: Opportunities in digital transformation
3. **Sustainable Solutions**: Growing focus on eco-friendly approaches

## Recommendations
- Monitor regulatory changes
- Explore partnership opportunities
- Invest in technology upgradation

*Note: Real AI analysis will be available once Gemini API is configured.*
"""
            data_source = "mock data - Gemini AI not available"

        print("✅ Analysis completed")

        return {
            "sector": sector,
            "report": analysis_report,
            "status": "success",
            "data_source": data_source,
            "gemini_available": GEMINI_AVAILABLE,
            "requests_used": get_token_stats(token)["requests_count"] if get_token_stats(token) else 0
        }

    except Exception as e:
        print(f"❌ Analysis failed: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
