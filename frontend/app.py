import gradio as gr
import requests
import json

API_URL = "http://localhost:11434/api/generate"

def get_recipe_response(user_input):
    response = requests.post("http://localhost:11434/api/generate", json={
        "model": "mistral",
        "prompt": user_input,
        "stream": True
    }, stream=True)

    response_text = ""
    for line in response.iter_lines():
        if line:
            data = json.loads(line.decode("utf-8"))
            if "response" in data:
                response_text += data["response"]
    return response_text


iface = gr.Interface(
    fn=get_recipe_response,
    inputs="text",
    outputs="text",
    title="AI Recipe Assistant",
    description="Ask me to generate a recipe using ingredients!"
)

if __name__ == "__main__":
    iface.launch()
