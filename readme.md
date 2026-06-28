## ✈️ TripPilot AI

An AI-powered travel planning application that generates personalized travel itineraries based on the user's destination, budget, travel style, duration, and interests.

Powered by Google Gemini AI, the application provides a complete travel plan through a simple and interactive interface.

### 📌 Problem Statement

Planning a trip often requires searching multiple platforms for flights, hotels, attractions, travel information, and budget options while organizing daily activities, making the process time-consuming and repetitive. 

Travelers often spend significant effort comparing options before creating a complete travel plan.

### 💡 Solution

TripPilot AI automates travel planning by using Generative AI to create a personalized travel plan, including flight and hotel recommendations, day-wise itinerary, budget analysis, travel tips, packing checklist, and travel essentials in a single application.

### ✨ Features

* Destination autocomplete with custom destination support
* Flight recommendations
* Hotel recommendations
* Day-wise itinerary
* Cost breakdown and budget analysis
* Packing checklist
* Travel essentials
* AI-generated travel summary

### 🛠️ Tech Stack

* Python
* Streamlit
* Google Gemini API
* Pandas

### ▶️ How to Run

1. Clone the repository
2. Install the required dependencies

   ```bash
   pip install -r requirements.txt
   ```
3. Create an environment variable named `GEMINI_API_KEY` and set it to your own Google Gemini API key.
   ```
   GEMINI_API_KEY=your_api_key
   ```
4. Start the application:

   ```bash
   streamlit run app.py
   ```
   
   
###  🌐 Live Demo
 
https://trippilot-ai.streamlit.app/


### 🚀 Future Improvements

* Live flight and hotel API integration
* Weather forecasts
* PDF itinerary export
* Interactive maps
* Enhanced UI using HTML & CSS
