from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY environment variable is not set.")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
    max_output_tokens=2048,
    google_api_key=API_KEY
)

experience_prompt = PromptTemplate.from_template("""
You are a friendly travel guide.

Your job:
- Take a travel plan and budget plan
- Make it engaging and easy to follow
- Add useful tips and suggestions

Include:
- Best time to visit places
- Food recommendations
- Smart tips (save money, avoid crowds, etc.)

Style:
- Friendly and human
- Not too long
- Easy to read

Input:

Travel Plan:
{locations}

Budget Plan:
{budget_plan}

Output:
""")

experience_agent = experience_prompt | llm


def generate_experience(locations, budget_plan):
    response = experience_agent.invoke({
        "locations": locations,
        "budget_plan": budget_plan
    })
    return response.content