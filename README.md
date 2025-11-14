# Trade Opportunities API

A FastAPI service that provides AI-powered market analysis and trade opportunity insights for specific sectors in India.

## 🚀 Features

- 🤖 **AI-Powered Analysis**: Google Gemini AI for intelligent market insights
- 📊 **Structured Reports**: Professional markdown format market analysis
- 🔐 **Security**: Bearer token authentication and rate limiting
- ⚡ **Fast Performance**: Async FastAPI with proper error handling
- 📈 **Multiple Sectors**: Technology, Pharmaceuticals, Agriculture, Automotive, etc.
- 💾 **Markdown Export**: Download analysis as `.md` files

## 🛠️ Technology Stack

- **Backend**: FastAPI
- **AI**: Google Gemini API
- **Authentication**: Bearer Tokens
- **Rate Limiting**: Custom in-memory implementation
- **Data Collection**: Enhanced market data with fallback
- **Validation**: Pydantic models

## 📋 Prerequisites

- Python 3.11+
- Google Gemini API key
- Virtual environment (recommended)

## ⚙️ Installation & Setup

### 1. Clone and Setup
```bash
# Create virtual environment
python -m venv trade_env

# Activate (Windows)
trade_env\Scripts\activate

# Activate (Mac/Linux)
source trade_env/bin/activate

### 2. Install Dependencies
pip install -r requirements.txt

3. Environment Configuration
Create .env file in project root:

GEMINI_API_KEY=your_gemini_api_key_here
SECRET_KEY=your_secret_key_here

Get Gemini API Key:
Visit: https://aistudio.google.com/app/apikey
Create API key
Copy to .env file

Generate SECRET_KEY:

4. Run the Application
uvicorn app.main:app --reload

The API will be available at: http://127.0.0.1:8000

API Documentation
Interactive Documentation
Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc

Available Endpoints
Public Endpoints (No Authentication Required)
GET / - API status and information

GET /status - System status check

POST /get-token - Get authentication token

Protected Endpoints (Require Bearer Token)
GET /analyze/{sector} - Get market analysis for a sector

GET /download/{sector} - Download analysis as .md file

GET /test-gemini - Test Gemini API connection

GET /token-stats - Check token usage statistics

 Authentication
1. Get Authentication Token
curl -X POST "http://127.0.0.1:8000/get-token"

Response:
{
  "token": "your_auth_token_here",
  "message": "Use this token in Authorization header",
  "rate_limit": "10 requests per minute"
}

2. Use Token in Requests
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:8000/analyze/technology"

Check Token Statistics
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:8000/token-stats"
     
     Example Response
{
  "sector": "technology",
  "report": "# Technology Sector - Market Analysis Report\n\n## Executive Summary\nThe Indian technology sector is experiencing robust growth, driven by digital transformation initiatives...\n\n## Current Market Trends\n- **Key trends and developments:** Increased adoption of cloud computing, AI, and IoT...\n- **Market drivers and challenges:**\n    - **Drivers:** Digital India initiative, increasing internet and smartphone penetration...\n    - **Challenges:** Data security concerns, infrastructure limitations...\n\n## Trade Opportunities\n- **Specific investment/trade opportunities:**\n    - **Software Development:** High demand for customized software solutions...\n    - **IT Services:** Outsourcing of IT support, infrastructure management...\n\n## Risk Assessment\n- **Market risks and challenges:**\n    - **Cybersecurity threats:** Increasing sophistication of cyberattacks...\n    - **Data privacy regulations:** Compliance with evolving data privacy laws...\n\n## Recommendations\n- **Actionable insights for traders/investors:**\n    - Focus on high-growth areas like AI, cybersecurity, and cloud computing...\n    - Target specific industry verticals with tailored solutions...",
  "status": "success",
  "data_source": "AI-powered analysis with models/gemini-2.0-flash",
  "gemini_available": true,
  "requests_used": 5
}

Security Features
Authentication: Bearer token system

Rate Limiting: 10 requests per minute per token

Input Validation: Sector name validation

Error Handling: Comprehensive error responses

Rate Limiting
Limit: 10 requests per minute per token

Response: 429 status code when exceeded

Message: "Rate limit exceeded. Maximum 10 requests per 60 seconds."

Configuration
Environment Variables
GEMINI_API_KEY: Your Google Gemini API key

SECRET_KEY: Application secret key for security

Rate Limiting Settings
Default: 10 requests per minute

Configurable in app/rate_limiter.py

Error Handling
The API returns appropriate HTTP status codes:

200 - Success

400 - Bad Request (invalid input)

401 - Unauthorized (invalid token)

429 - Too Many Requests (rate limit exceeded)

500 - Internal Server Error