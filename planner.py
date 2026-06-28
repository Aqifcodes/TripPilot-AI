import google.generativeai as genai
import json


def generate_travel_plan(destination, days, budget, travel_style, preferences_text, api_key):

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-3.1-flash-lite")


    prompt = f"""
You are an expert AI Travel Operations Agent.

A user wants a personalized travel plan.

Travel Details

Destination: "{destination}"

Duration: "{days} days"

Budget: "₹{budget}"

Travel Style: "{travel_style}"

Additional Preferences: "{preferences_text}"

Your responsibilities:
1. Recommend 3 realistic flight options.
2. Recommend 3 hotels with a short reason why each is suitable.
3. Create a day-wise itinerary covering morning, afternoon and evening activities.
4. Optimize the plan so that the total estimated cost stays within the given budget.
5. Recommend popular attractions and experiences.
6. Suggest practical travel tips for a smooth journey.
7. Generate a concise overall travel summary.

Respond ONLY in this exact JSON format:

{{
    "destination": "destination name",

    "flight_recommendations": [
        "Flight option 1",
        "Flight option 2",
        "Flight option 3"
    ],

    "hotel_recommendations": [
        "Hotel 1 - short reason",
        "Hotel 2 - short reason",
        "Hotel 3 - short reason"
    ],

"day_wise_itinerary":[
{{
"day":"Day 1",
"morning":"Morning activity",

"afternoon":"Afternoon activity",

"evening":"Evening activity"
}}
],

    "cost_breakdown": {{
        "Flights": "₹xxxx",
        "Hotels": "₹xxxx",
        "Food": "₹xxxx",
        "Transport": "₹xxxx",
        "Activities": "₹xxxx",
        "Total": "₹xxxx"
    }},

    "budget_analysis":{{
    "status":"Within Budget / Exceeds Budget",
    "remaining_budget":"₹xxxx",
    "message":"Short explanation"
}},

    "travel_tips": [
        "Tip 1",
        "Tip 2",
        "Tip 3"
    ],

    "packing_checklist":[
    "item1",
    "item2",
    "item3",
    "item4",
    "item5",
    "item6"
],

"travel_essentials":{{
    "currency":"currency name",
    "currency_tip":"simple currency advice",
    "payment_tip":"cash/card advice"
}},

    "summary": "A short 3-4 sentence travel summary."
}}

Important Instructions:

• Return ONLY valid JSON.
• Do NOT use markdown.
• Do NOT wrap the response inside ```json.
• Keep recommendations practical and realistic.
• Keep explanations concise and easy to understand.
• Ensure the total cost does not exceed the user's budget.
• Prefer highly rated and popular travel options.
. Write all explanations at an 8th-grade reading level using simple, everyday language.
. Analyze whether the generated travel plan stays within the user's budget.

If total cost is less than budget:
Return "Within Budget" and calculate remaining budget.

If total cost exceeds budget:
Return "Exceeds Budget" and calculate extra amount required.

Provide a short one-line explanation.

Generate a practical packing checklist based on destination,
weather and travel duration.
Keep it short and useful.

Provide the destination currency and
one practical payment tip.
Do not provide exact exchange rates,
as they change frequently.
"""
    
    response = model.generate_content(prompt)

    text = response.text.strip()

    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "")

    return json.loads(text)