import os
import json
import logging
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def classify_message(text: str) -> dict | None:
    prompt = f"""
    You are an autonomous medical triage assistant for Nuvyren, a healthcare clinic management platform.
    Analyze the patient message below and extract the required information into a valid JSON object.

    Rules:
    1. "patient_name": Extract the patient's full name. If not mentioned, return "Unknown".
    2. "intent": Classify strictly into one of these exact categories: "Medical_Urgency", "Scheduling", "Billing", "Cancellation", or "General".
    3. "priority": Rate urgency as an integer from 1 to 5 (1 = routine/low, 3 = moderate, 5 = life-threatening emergency).
    4. "summary": Write a concise 1-sentence summary in English (maximum 15 words).

    Return ONLY the raw JSON object with these exact keys.

    Patient message:
    {text}
    """
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )
        return json.loads(response.text)

    except Exception as e:
        logging.error(f"Failed to classify message via Gemini API: {e}")
        return None
