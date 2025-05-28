import os
import google.generativeai as genai
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
import yaml

# Initialize Rich console for better output formatting
console = Console()

# Load the API key from .env file
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    console.print(
        "[bold red]Error: Missing Google API Key. Set it in the .env file.[/bold red]"
    )
    raise ValueError("Missing Google API Key. Set it in the .env file.")

# Configure Gemini API
try:
    genai.configure(api_key=GOOGLE_API_KEY)
except Exception as e:
    console.print(
        f"[bold red]API Configuration Error: {type(e).__name__} - {str(e)}[/bold red]"
    )
    raise

# List available models
console.print("[bold yellow]Listing available models for this API key:[/bold yellow]")
try:
    models = genai.list_models()
    for model in models:
        console.print(f"Model: {model.name}")
except Exception as e:
    console.print(
        f"[bold red]Error listing models: {type(e).__name__} - {str(e)}[/bold red]"
    )
    raise

# Initialize the model
try:
    model = genai.GenerativeModel("gemini-pro")  # Make sure this model is available
except Exception as e:
    console.print(
        f"[bold red]Model Initialization Error: {type(e).__name__} - {str(e)}[/bold red]"
    )
    raise

# Load prompt template
try:
    with open("prompts/knowledge_assistant.yaml", "r") as file:
        prompt_template = yaml.safe_load(file)
    if not (isinstance(prompt_template, list) and len(prompt_template) >= 2):
        raise ValueError("YAML file must be a list with at least two items.")
except Exception as e:
    console.print(
        f"[bold red]Error loading YAML file: {type(e).__name__} - {str(e)}[/bold red]"
    )
    raise

# Store conversation history
conversation_history = []

def run_prompt():
    console.print(
        "[bold green]Welcome to the AI-Powered Interactive Knowledge Assistant![/bold green]"
    )
    console.print(
        "Type your question or command below. Enter 'exit' or 'quit' to stop.\n"
    )

    while True:
        user_input = console.input("[bold cyan]You: [/bold cyan]")
        if user_input.strip().lower() in {"exit", "quit"}:
            console.print("[bold yellow]Exiting assistant. Goodbye![/bold yellow]")
            break

        # Add user input to conversation history
        conversation_history.append(
            {"role": "user", "content": user_input}
        )

        # Prepare the prompt using the template
        system_prompt = prompt_template[0]["content"]
        user_prompt = prompt_template[1]["content"].replace(
            "{{USER_INPUT}}", user_input
        )
        history_text = "\n".join(
            [f"{msg['role']}: {msg['content']}" for msg in conversation_history[:-1]]
        )
        if history_text:
            full_prompt = (
                f"{system_prompt}\n\nConversation history:\n{history_text}\n\n{user_prompt}"
            )
        else:
            full_prompt = f"{system_prompt}\n\n{user_prompt}"

        try:
            # Send the full prompt to the Gemini Pro API
            response = model.generate_content(full_prompt)
            # The response structure may vary; adjust as needed
            assistant_response = getattr(response, "text", str(response))

            # Add assistant response to conversation history
            conversation_history.append(
                {"role": "assistant", "content": assistant_response}
            )

            # Display the response using Rich Markdown
            console.print(Markdown(f"**Assistant:** {assistant_response}"))
            console.print()  # Add a newline for readability
        except Exception as e:
            console.print(
                f"[bold red]Error: {type(e).__name__} - {str(e)}[/bold red]"
            )

if __name__ == "__main__":
    run_prompt()
