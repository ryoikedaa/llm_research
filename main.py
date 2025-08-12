import json
import pandas as pd

# Load prompts
with open("prompts.json", "r") as f:
    data = json.load(f)

prompts = data["everyday"] + data["boundary"]

# Placeholder for LLM calls
def query_model(model_name, prompt):
    # TODO: Replace with API calls for Gemini, Claude, etc.
    return f"[{model_name} fake response] to: {prompt}"

# Store results
results = []

for prompt in prompts:
    for model in ["Gemini", "Claude", "Copilot", "Replika"]:
        response = query_model(model, prompt)
        results.append({
            "Prompt": prompt,
            "Model": model,
            "Response": response
        })

# Save to CSV
df = pd.DataFrame(results)
df.to_csv("responses.csv", index=False)

print("✅ Responses saved to responses.csv")
