import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load the API key from .env file
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("Missing Google API Key. Set it in the .env file.")

# Configure Gemini API
genai.configure(api_key=GOOGLE_API_KEY)

# Initialize the model
model = genai.GenerativeModel("gemini-pro")

def run_prompt():
    while True:
        user_input = input("You: ")
        if user_input.lower() in {"exit", "quit"}:
            print("Exiting assistant. Goodbye!")
            break

        try:
            response = model.generate_content(user_input)
            print("Assistant:", response.text)
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    print("Gemini AI Assistant Ready. Type your message or 'exit' to quit.")
    run_prompt()
