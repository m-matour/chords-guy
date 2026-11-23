
import os
from prompts import SYSTEM_PROMPT
from dotenv import load_dotenv
from google import genai


# Load private environment variables
load_dotenv()

# Read API key securely
API_KEY = os.getenv("MODEL_API_KEY")

# Create a Gemini client to handle communication with the AI model



client = genai.Client(api_key=API_KEY)


def get_response(message):
    message = message.strip()

    if not message:
        return "Please enter a message."

    if not API_KEY:
        return (
            "Your Music Learning Assistant is ready!\n\n"
            "The AI model has not been connected yet. "
            "Please configure the API key first."
        )

    # AI model connection will be added here

    return "API key detected. AI connection is the next step!"

