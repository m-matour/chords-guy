
import os
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

# Retrieve the API key
API_KEY = os.getenv("MODEL_API_KEY")

# Use a stable model
MODEL_ID = "gemini-3.5-flash-lite"

# Initialize the Gemini API client
client = genai.Client(api_key=API_KEY) if API_KEY else None


def get_response(message: str) -> str:
    message = message.strip()

    if not message:
        return "Please enter a message."

    if client is None:
        return "API key not found. Please check your .env file."

    try:
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=message,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.5,
                max_output_tokens=1000
            )
        )

        return response.text or "I couldn't generate a response."

    except Exception as e:
        # This will show the real error both in terminal and in the chat
        print("Gemini API Error:", repr(e))
        return f"Error talking to the AI: {str(e)}"