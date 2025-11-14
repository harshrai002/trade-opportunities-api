import google.generativeai as genai
import os
from dotenv import load_dotenv
import json
import re

load_dotenv()


class GeminiAnalyzer:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")

        genai.configure(api_key=api_key)

        # Use the available models from your list
        self.model = self._get_working_model()
        print(f"✅ Gemini AI Client initialized with model: {self.model_name}")

    def _get_working_model(self):
        """Use the available models that support generateContent"""
        working_models = [
            'models/gemini-2.0-flash',  # Fast model
            'models/gemini-2.0-flash-001',  # Stable version
            'models/gemini-2.0-flash-lite',  # Lite version
            'models/gemini-2.0-pro-exp',  # Pro experimental
            'models/gemini-flash-latest',  # Latest flash
            'models/gemini-pro-latest',  # Latest pro
        ]

        for model_name in working_models:
            try:
                print(f"🔧 Trying model: {model_name}")
                model = genai.GenerativeModel(model_name)
                # Test with a simple prompt
                response = model.generate_content("Say 'Hello' in a creative way.")
                print(f"✅ Model {model_name} works!")
                self.model_name = model_name
                return model
            except Exception as e:
                print(f"❌ Model {model_name} failed: {str(e)[:100]}...")
                continue

        raise Exception("No working Gemini model found.")

    def _clean_markdown_response(self, text: str) -> str:
        """Remove code block wrappers from the response"""
        # Remove ```markdown and ``` wrappers
        if text.startswith("```markdown") and text.endswith("```"):
            # Remove the first and last lines
            lines = text.split('\n')
            if len(lines) >= 3:
                return '\n'.join(lines[1:-1])

        # Also handle cases where it might be just ``` without markdown
        if text.startswith("```") and text.endswith("```"):
            lines = text.split('\n')
            if len(lines) >= 3:
                return '\n'.join(lines[1:-1])

        return text

    async def analyze_market_data(self, sector: str, market_data: dict) -> str:
        """Analyze market data and generate clean markdown report"""

        prompt = f"""
        CRITICAL FORMATTING REQUIREMENTS:
        - Output MUST be pure, clean Markdown format without any code block wrappers
        - Use ACTUAL line breaks between paragraphs and sections, NOT \\n or \\n or any other escape sequences
        - Format must be directly copy-pasteable to .md files without any modifications
        - Start immediately with the content (no introductory text like "Here is your report")
        - Use proper Markdown headers (##), bullet points (-), and sections
        - Ensure proper spacing between all elements
        - Absolutely NO JSON formatting, NO escape sequences, NO code blocks

        CONTENT REQUIREMENTS:
        - Be comprehensive, analytical and data-driven
        - Use clear, professional business language
        - Structure content with logical sections
        - Provide actionable insights for traders and investors
        - Focus on practical trade opportunities in the Indian market context

        You are a senior market research analyst specializing in Indian sectors.
        Analyze the market for the {sector} sector in India and generate a comprehensive trade opportunities report.

        REPORT STRUCTURE - Follow this EXACT format:

        # {sector.title()} Sector - Market Analysis Report

        ## Executive Summary
        Provide a concise overview of current market conditions, key growth drivers, and primary investment opportunities in the Indian {sector} sector.

        ## Current Market Trends
        - **Key trends and developments:** Highlight 3-5 major trends shaping the sector
        - **Market drivers and challenges:** Separate clear drivers from challenges
        - **Growth patterns:** Include specific growth rates, market size data where available

        ## Trade Opportunities
        - **Specific investment/trade opportunities:** List concrete opportunities with clear value propositions
        - **Growth areas and emerging segments:** Identify high-potential sub-sectors
        - **Export/import potential:** Detail international trade opportunities

        ## Risk Assessment
        - **Market risks and challenges:** Analyze both internal and external risks
        - **Regulatory considerations:** Cover relevant policies, compliance requirements
        - **Competitive landscape:** Map key players and market dynamics

        ## Recommendations
        - **Actionable insights for traders/investors:** Provide practical, implementable advice
        - **Strategic recommendations:** Offer medium to long-term strategic guidance
        - **Timing considerations:** Suggest optimal timing for market entry/investments

        Return ONLY the clean Markdown content without any wrappers, explanations, or additional text.
        The output should be ready to use directly in a .md file.
        """

        try:
            print(f"🔍 Generating AI analysis for {sector} sector...")
            response = self.model.generate_content(prompt)
            print("✅ AI analysis completed successfully!")

            # Clean the response by removing code blocks
            clean_response = self._clean_markdown_response(response.text)

            # Additional cleanup to ensure no escape sequences
            clean_response = clean_response.replace('\\n', '\n')
            clean_response = clean_response.replace('\\t', '    ')

            return clean_response

        except Exception as e:
            error_msg = f"# Error in Analysis\n\nUnable to generate analysis: {str(e)}"
            print(f"❌ Gemini API Error: {e}")
            return error_msg


# Initialize the analyzer
try:
    gemini_analyzer = GeminiAnalyzer()
    GEMINI_AVAILABLE = True
except Exception as e:
    print(f"❌ Failed to initialize Gemini: {e}")
    gemini_analyzer = None
    GEMINI_AVAILABLE = False



# import google.generativeai as genai
# import os
# from dotenv import load_dotenv
# import json
# import re
# from datetime import datetime
#
# load_dotenv()
#
#
# class GeminiAnalyzer:
#     def __init__(self):
#         api_key = os.getenv("GEMINI_API_KEY")
#         if not api_key:
#             raise ValueError("GEMINI_API_KEY not found in environment variables")
#
#         genai.configure(api_key=api_key)
#
#         # Use the available models from your list
#         self.model = self._get_working_model()
#         print(f"✅ Gemini AI Client initialized with model: {self.model_name}")
#
#     def _get_working_model(self):
#         """Use the available models that support generateContent"""
#         working_models = [
#             'models/gemini-2.0-flash',  # Fast model
#             'models/gemini-2.0-flash-001',  # Stable version
#             'models/gemini-2.0-flash-lite',  # Lite version
#             'models/gemini-2.0-pro-exp',  # Pro experimental
#             'models/gemini-flash-latest',  # Latest flash
#             'models/gemini-pro-latest',  # Latest pro
#         ]
#
#         for model_name in working_models:
#             try:
#                 print(f"🔧 Trying model: {model_name}")
#                 model = genai.GenerativeModel(model_name)
#                 # Test with a simple prompt
#                 response = model.generate_content("Say 'Hello' in a creative way.")
#                 print(f"✅ Model {model_name} works!")
#                 self.model_name = model_name
#                 return model
#             except Exception as e:
#                 print(f"❌ Model {model_name} failed: {str(e)[:100]}...")
#                 continue
#
#         raise Exception("No working Gemini model found.")
#
#     def _clean_markdown_response(self, text: str) -> str:
#         """Remove code block wrappers from the response"""
#         # Remove ```markdown and ``` wrappers
#         if text.startswith("```markdown") and text.endswith("```"):
#             # Remove the first and last lines
#             lines = text.split('\n')
#             if len(lines) >= 3:
#                 text = '\n'.join(lines[1:-1])
#
#         # Also handle cases where it might be just ``` without markdown
#         if text.startswith("```") and text.endswith("```"):
#             lines = text.split('\n')
#             if len(lines) >= 3:
#                 text = '\n'.join(lines[1:-1])
#
#         return text
#
#     async def analyze_market_data(self, sector: str, market_data: dict) -> str:
#         """Analyze market data and generate clean markdown report"""
#
#         prompt = f"""
#         CRITICAL FORMATTING REQUIREMENTS:
#         - Output MUST be pure, clean Markdown format without any code block wrappers
#         - Use ACTUAL line breaks between paragraphs and sections, NOT \\n escape sequences
#         - Format must be directly copy-pasteable to .md files without any modifications
#         - Start immediately with the content (no introductory text like "Here is your report")
#         - Use proper Markdown headers (##), bullet points (-), and sections
#         - Ensure proper spacing between all elements
#         - Absolutely NO JSON formatting, NO escape sequences, NO code blocks
#
#         CONTENT REQUIREMENTS:
#         - Be comprehensive, analytical and data-driven
#         - Use clear, professional business language
#         - Structure content with logical sections
#         - Provide actionable insights for traders and investors
#         - Focus on practical trade opportunities in the Indian market context
#
#         You are a senior market research analyst specializing in Indian sectors.
#         Analyze the market for the {sector} sector in India and generate a comprehensive trade opportunities report.
#
#         REPORT STRUCTURE - Follow this EXACT format:
#
#         # {sector.title()} Sector - Market Analysis Report
#
#         ## Executive Summary
#         Provide a concise overview of current market conditions, key growth drivers, and primary investment opportunities in the Indian {sector} sector.
#
#         ## Current Market Trends
#         - **Key trends and developments:** Highlight 3-5 major trends shaping the sector
#         - **Market drivers and challenges:** Separate clear drivers from challenges
#         - **Growth patterns:** Include specific growth rates, market size data where available
#
#         ## Trade Opportunities
#         - **Specific investment/trade opportunities:** List concrete opportunities with clear value propositions
#         - **Growth areas and emerging segments:** Identify high-potential sub-sectors
#         - **Export/import potential:** Detail international trade opportunities
#
#         ## Risk Assessment
#         - **Market risks and challenges:** Analyze both internal and external risks
#         - **Regulatory considerations:** Cover relevant policies, compliance requirements
#         - **Competitive landscape:** Map key players and market dynamics
#
#         ## Recommendations
#         - **Actionable insights for traders/investors:** Provide practical, implementable advice
#         - **Strategic recommendations:** Offer medium to long-term strategic guidance
#         - **Timing considerations:** Suggest optimal timing for market entry/investments
#
#         Return ONLY the clean Markdown content without any wrappers, explanations, or additional text.
#         The output should be ready to use directly in a .md file.
#         """
#
#         try:
#             print(f"🔍 Generating AI analysis for {sector} sector...")
#             response = self.model.generate_content(prompt)
#             print("✅ AI analysis completed successfully!")
#
#             # Clean the response by removing code blocks
#             clean_response = self._clean_markdown_response(response.text)
#
#             # Additional cleanup to ensure no escape sequences
#             clean_response = clean_response.replace('\\n', '\n')
#             clean_response = clean_response.replace('\\t', '    ')
#
#             return clean_response
#
#         except Exception as e:
#             error_msg = f"# Error in Analysis\n\nUnable to generate analysis: {str(e)}"
#             print(f"❌ Gemini API Error: {e}")
#             return error_msg
#
#     async def analyze_and_save_market_data(self, sector: str, market_data: dict, save_path: str = None) -> dict:
#         """Analyze market data, generate report and save directly to .md file"""
#
#         # Generate the analysis
#         report_content = await self.analyze_market_data(sector, market_data)
#
#         # Create filename if not provided
#         if not save_path:
#             timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#             save_path = f"reports/{sector}_market_analysis_{timestamp}.md"
#
#         # Ensure directory exists
#         os.makedirs(os.path.dirname(save_path), exist_ok=True)
#
#         # Save directly to .md file
#         try:
#             with open(save_path, "w", encoding="utf-8") as f:
#                 f.write(report_content)
#             print(f"✅ Report saved successfully to: {save_path}")
#
#             return {
#                 "sector": sector,
#                 "report": report_content,
#                 "saved_path": save_path,
#                 "status": "success",
#                 "data_source": f"AI-powered analysis with {self.model_name}",
#                 "gemini_available": True,
#                 "file_verified": True,
#                 "timestamp": datetime.now().isoformat()
#             }
#
#         except Exception as e:
#             error_msg = f"Error saving report: {str(e)}"
#             print(f"❌ {error_msg}")
#             return {
#                 "sector": sector,
#                 "report": report_content,
#                 "saved_path": None,
#                 "status": "error",
#                 "error": error_msg,
#                 "gemini_available": True,
#                 "file_verified": False
#             }
#
#
# # Initialize the analyzer
# try:
#     gemini_analyzer = GeminiAnalyzer()
#     GEMINI_AVAILABLE = True
# except Exception as e:
#     print(f"❌ Failed to initialize Gemini: {e}")
#     gemini_analyzer = None
#     GEMINI_AVAILABLE = False