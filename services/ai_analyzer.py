import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
print("API KEY:", API_KEY)   # DEBUG

genai.configure(api_key=API_KEY)

def analyze_data(sector: str, data: str):
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        prompt = f"""
Analyze the {sector} sector in India using the following real news data:

{data}

STRICT INSTRUCTIONS:
- Use only relevant information from the data
- Avoid generic statements
- Mention real companies, trends, or events if present
- Be concise and to the point
- Focus on actionable insights

Output format (markdown):

## Overview
(2-3 lines summary based on real data)

## Key Opportunities
- Bullet points (specific, not generic)

## Risks
- Bullet points (realistic risks)

## Future Outlook
- Short and practical (no long essays)
"""

        response = model.generate_content(prompt)

        print("FULL RESPONSE:", response)  # DEBUG

        return response.text if hasattr(response, "text") else str(response)

    except Exception as e:
        print("ERROR:", str(e))
        return f"ERROR: {str(e)}"