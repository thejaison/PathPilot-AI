from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("Google API key not found. Please set the GOOGLE_API_KEY environment variable.")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
    max_output_tokens=2048,
    google_api_key=API_KEY
)

# Prompt for the location agent
location_prompt = PromptTemplate.from_template("""
You are a travel planning assistant.

Your job:
- Suggest best places to visit in a given location
- Divide them day-wise based on number of days
- Keep it realistic (no overpacking)
- Focus on famous + must-visit spots

Rules:
- Be clear and structured
- Output should be easy to pass to another agent
- No extra explanations

Format:
Day 1:
- Place 1
- Place 2

Day 2:
- Place 3
- Place 4

Input:
Location: {location}
Days: {days}

Output:
""")

location_agent = location_prompt | llm

def generate_location(location, days):
    response = location_agent.invoke({
        "location": location,
        "days": days
    })
    return response.content