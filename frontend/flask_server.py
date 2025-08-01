from flask import Flask, request, jsonify, render_template_string
import requests
import json

app = Flask(__name__)

def get_ai_response(user_input):
    try:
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
    except Exception as e:
        return f"Error: {str(e)}"

@app.route("/")
def index():
    with open("appd.html", "r") as f:
        return f.read()

@app.route("/ask-ai", methods=["POST"])
def ask_ai():
    user_input = request.json.get("prompt")
    response_text = get_ai_response(user_input)
    return jsonify({"response": response_text})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
