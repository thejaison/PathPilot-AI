from agents.location_agent import generate_location
from agents.budget_agent import generate_budget_plan
from agents.experience_agent import generate_experience

def plan_trip(location, budget, days):
    locations = generate_location(location, days)

    budget_plan = generate_budget_plan(locations, budget, days)

    final_output = generate_experience(locations, budget_plan)

    return final_output

# Testing
if __name__ == "__main__":
    result = plan_trip("Chennai", 5000, 2)
    print(result)