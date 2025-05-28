models = genai.list_models()
for model in models:
    console.print(f"Model: {model.name}")
