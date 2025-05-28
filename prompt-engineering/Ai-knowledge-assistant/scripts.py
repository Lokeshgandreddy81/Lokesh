import os
import google.generativeai as genai
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown

# Initialize Rich console for better output formatting
console = Console()

# Load the API key from .env file
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    console.print("[bold red]Error: Missing Google API Key. Set it in the .env file.[/bold red]")
    raise ValueError("Missing Google API Key. Set it in the .env file.")

# Configure Gemini API
try:
    genai.configure(api_key=GOOGLE_API_KEY)
except Exception as e:
    console.print(f"[bold red]API Configuration Error: {type(e).__name__} - {str(e)}[/bold red]")
    raise

# Initialize the model
try:
    model = genai.GenerativeModel("gemini-pro")  # Replace with the correct model name if needed
except Exception as e:
    console.print(f"[bold red]Model Initialization Error: {type(e).__name__} - {str(e)}[/bold red]")
    raise

# Store conversation history
conversation_history = []

def run_prompt():
    console.print("[bold green]Welcome to the AI-Powered Interactive Knowledge Assistant![/bold green]")
    console.print("Type your question or command below. Enter 'exit' or 'quit' to stop.\n")

    while True:
        # Get user input with Rich prompt
        user_input = console.input("[bold cyan]You: [/bold cyan]")
        if user_input.lower() in {"exit", "quit"}:
            console.print("[bold yellow]Exiting assistant. Goodbye![/bold yellow]")
            break

        # Add user input to conversation history
        conversation_history.append({"role": "user", "content": user_input})

        # Prepare the prompt with conversation history
        history_text = "\n".join([f"{msg['role']}: {msg['content']}" for msg in conversation_history])
        full_prompt = f"Conversation history:\n{history_text}\n\nAnswer the latest user query as an AI assistant."

        try:
            # Send the full prompt (including history) to the Gemini Pro API
            response = model.generate_content(full_prompt)
            assistant_response = response.text

            # Add assistant response to conversation history
            conversation_history.append({"role": "assistant", "content": assistant_response})

            # Display the response using Rich Markdown
            console.print(Markdown(f"**Assistant:** {assistant_response}"))
            console.print()  # Add a newline for readability
        except Exception as e:
            console.print(f"[bold red]Error: {type(e).__name__} - {str(e)}[/bold red]")

if __name__ == "__main__":
    run_prompt()