import os
import yaml
from flask import Flask, render_template, request, jsonify
from openai import OpenAI

# Load YAML
with open("config.yaml", "r") as f:
    config = yaml.safe_load(f) or {}

MODEL = config.get("openai", {}).get("model", "gpt-4o-mini")

app = Flask(__name__)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = config["openai"]["model"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": user_message}
            ]
        )

        reply = response.choices[0].message.content
        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"reply": "Error: " + str(e)})

if __name__ == "__main__":
    app.run()