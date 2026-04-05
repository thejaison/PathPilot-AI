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

budget_prompt = PromptTemplate.from_template("""
You are a travel budget planner.

Your job:
- Take a travel plan (places list)
- Optimize it according to user's budget
- Estimate costs realistically

Include:
- Travel cost
- Food cost
- Entry tickets
- Stay (basic estimate)

Rules:
- Do NOT remove important places unless budget is too low
- Adjust plan smartly (cheap transport, cheaper food, etc.)
- Keep output structured

Format:

Trip Plan:
{locations}

Budget: {budget}
Days: {days}

Output:

Total Estimated Cost: ₹XXXX

Breakdown:
- Travel: ₹XXX
- Food: ₹XXX
- Entry Fees: ₹XXX
- Stay: ₹XXX

Optimization Notes:
- ...
- ...
""")

budget_agent = budget_prompt | llm

def generate_budget_plan(locations, budget, days):
    response = budget_agent.invoke({
        "locations": locations,
        "budget": budget,
        "days": days
    })
    return response.content