from agents.location_agent import generate_location
from agents.budget_agent import generate_budget_plan

locations = generate_location("Paris", 3)
result = generate_budget_plan(locations, 5000, 2)
print(result)