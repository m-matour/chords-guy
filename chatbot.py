
import os
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("MODEL_API_KEY")
MODEL_ID = "gemini-3.5-flash-lite"

client = genai.Client(api_key=API_KEY) if API_KEY else None


def get_response(messages: list) -> str:
    """
    messages = list of dicts: [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}, ...]
    """
    if not messages:
        return "Please enter a message."

    if client is None:
        return "API key not found. Please check your .env file."

    try:
        # Convert our simple message list into the format Gemini expects
        contents = []
        for msg in messages:
            role = "user" if msg["role"] == "user" else "model"
            contents.append(
                types.Content(
                    role=role,
                    parts=[types.Part(text=msg["content"])]
                )
            )

        response = client.models.generate_content(
            model=MODEL_ID,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.5,
                max_output_tokens=1200
            )
        )

        return response.text or "I couldn't generate a response."

    except Exception as e:
        print("Gemini API Error:", repr(e))
        return f"Error talking to the AI: {str(e)}"