
import json
from config import client, MODEL_NAME


def create_plan(goal):
    prompt = f"""
You are an intelligent research planning agent.

The user wants to achieve this goal:
{goal}

Create a clear research plan with 3 to 5 steps.

Each step must explain:
- What information to search for
- Why the information is needed

Return ONLY valid JSON in this format:
{{
    "goal": "user goal",
    "steps": [
        {{
            "step": 1,
            "description": "Search for background information"
        }},
        {{
            "step": 2,
            "description": "Find reliable sources"
        }}
    ]
}}
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    try:
        plan = json.loads(response.text)
        return plan
    except (json.JSONDecodeError, TypeError):
        raise ValueError("Gemini returned an invalid plan. Please try again.")
