import streamlit as st
from planner import generate_travel_plan
import pandas as pd
import os

API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="TripPilot AI",
    page_icon="✈️",
    layout="centered"
)
st.markdown("""
<style>

.main{
    max-width:900px;
}

.title-card{
    background:#1e3a8a;
    color:white;
    padding:18px;
    border-radius:12px;
    text-align:center;
    margin-bottom:18px;
}

.section-card{
    background:#f8fafc;
    border-left:6px solid #2563eb;
    padding:18px;
    border-radius:10px;
    margin-bottom:15px;
}

.flight-card{
    background:#1f2937;
    color:white;
    border-left:6px solid #3b82f6;
    border-radius:10px;
    padding:18px;
    margin-bottom:15px;
}

# .hotel-card{
#     background:#1f3b2d;
#     border-left:6px solid #22c55e;
#     color:white;
#     padding:16px;
#     border-radius:10px;
#     margin-bottom:12px;
# }
            
.hotel-card{
    background:#1f3b2d;
    color:white;
    border-left:6px solid #22c55e;
    border-radius:10px;
    padding:18px;
    margin-bottom:15px;
}


.cost-card{
    background:#4a3418;
    color:white;
    border-left:6px solid #f59e0b;
    border-radius:10px;
    padding:18px;
    margin-bottom:15px;
}
            
.tip-card{
    background:#3f3a13;
    border-left:6px solid #eab308;
    color:white;
    padding:16px;
    border-radius:10px;
    margin-bottom:12px;
}

.summary-card{
    background:#312e81;
    border-left:6px solid #818cf8;
    color:white;
    padding:18px;
    border-radius:10px;
    margin-top:15px;
}

</style>
""", unsafe_allow_html=True)


st.title("✈️ TripPilot AI")

st.write("Plan your complete trip in seconds using AI.")

# Load destinations
destinations_df = pd.read_csv("destinations.csv")

destination_options = (
    destinations_df["destination"] + ", " +
    destinations_df["country"]
).tolist()

# 🌍 Destination
use_custom = st.checkbox("Can't find your destination? Enter manually")

if use_custom:
    destination = st.text_input(
        "🌍 Enter Custom Destination",
        placeholder="e.g. Hyderabad"
    )
else:
    destination = st.selectbox(
        "🌍 Search Destination",
        options=destination_options,
        index=None,
        placeholder="Start typing..."
    )

days = st.number_input(
    "📅 Number of Days",
    min_value=1,
    max_value=30,
    value=3
)

budget = st.number_input(
    "💰 Budget (₹)",
    min_value=1000,
    value=80000,
    step=500
)

travel_style = st.selectbox(
    "🎯 Travel Style",
    [
        "Budget",
        "Family",
        "Luxury",
        "Adventure",
        "Couple",
        "Solo"
    ]
)

preferences = st.multiselect(
    "❤️ Travel Interests",
    [
        "Beaches",
        "Adventure",
        "Nature",
        "Shopping",
        "Nightlife",
        "Local Food",
        "Culture",
        "Historical Sites",
        "Photography",
        "Luxury",
        "Family Friendly",
        "Relaxation",
        "Wildlife",
        "Hiking",
        "Water Sports"
    ]
)
preferences_text = ", ".join(preferences)

generate = st.button(
    "✨ Generate Travel Plan",
    use_container_width=True
)

if generate:
    if destination is None:
        st.warning("Please select a destination.")
        st.stop()

    with st.spinner("Planning your trip..."):

        result = generate_travel_plan(
            destination,
            days,
            budget,
            travel_style,
            preferences,
            API_KEY
        )

    st.success("Travel Plan Generated Successfully!")

    st.subheader(f"🌍 {result['destination']}")

    st.subheader("✈ Flight Recommendations")

    for flight in result["flight_recommendations"]:

        st.markdown(f"""<div class="flight-card">
        {flight}
        </div>""",unsafe_allow_html=True)

    st.subheader("🏨 Hotel Recommendations")

    for hotel in result["hotel_recommendations"]:

        st.markdown(f"""<div class="hotel-card">
            {hotel}
            </div> """,unsafe_allow_html=True)
        
    st.subheader("📅 Day-wise Itinerary")

    for day in result["day_wise_itinerary"]:

        with st.expander(day["day"], expanded=True):

            st.markdown(f"☀️ **Morning**")

            st.write(day["morning"])

            st.markdown("---")

            st.markdown(f"🌤️ **Afternoon**")

            st.write(day["afternoon"])

            st.markdown("---")

            st.markdown(f"🌙 **Evening**")

            st.write(day["evening"])

    st.subheader("💰 Cost Breakdown")
    cost = result["cost_breakdown"]
    col1, col2 = st.columns(2)
    with col1:
        st.metric("✈ Flights", cost["Flights"])
        st.metric("🍽 Food", cost["Food"])
        st.metric("🎯 Activities", cost["Activities"])
    with col2:
        st.metric("🏨 Hotels", cost["Hotels"])
        st.metric("🚕 Transport", cost["Transport"])
        st.metric("💵 Total", cost["Total"])
    
    st.subheader("📊 Budget Analysis")
    budget = result["budget_analysis"]

    if budget["status"] == "Within Budget":
        st.success(
        f"""✅ {budget["status"]}
        💰 Remaining Budget : {budget["remaining_budget"]}
        {budget["message"]}""")
    else:
        st.error(f""" ⚠ {budget["status"]}
        💰 Extra Needed : {budget["remaining_budget"]}
        {budget["message"]}""")

    st.subheader("🎒 Travel Tips")
    for tip in result["travel_tips"]:
        st.markdown(f"""<div class="tip-card">{tip}</div>
        """, unsafe_allow_html=True)
        
    st.subheader("🎒 Packing Checklist")
    for item in result["packing_checklist"]:
        st.markdown(f"• {item}")

    st.subheader("💱 Travel Essentials")
    essential = result["travel_essentials"]

    st.markdown(f"""
**💵 Currency**

{essential["currency"]}

**💡 Currency Tip**

{essential["currency_tip"]}

**💳 Payment Tip**

{essential["payment_tip"]}
""")


    st.subheader("📝 AI Travel Summary")
    st.markdown(f"""
        <div class="summary-card">
        <h4>📝 AI Travel Summary</h4>
        {result["summary"]}
        </div>""",unsafe_allow_html=True)

    st.divider()
    st.caption("✈ TripPilot AI • Powered by Gemini")