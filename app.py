from flask import Flask, render_template, request, jsonify
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

print("API KEY:", os.getenv("AIzaSyCg3l8rExXaJaCEnlW8Mdc1jtd3cVIx76k"))


client = genai.Client(api_key=os.getenv("AIzaSyCg3l8rExXaJaCEnlW8Mdc1jtd3cVIx76k"))

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat_route():
    user_message = request.json["message"]
    print("Received message:", user_message) 

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_message
        )
        return jsonify({"reply": response.text})
    except Exception as e:
        print("Error:", e)
        return jsonify({"reply": "Sorry, something went wrong!"})


if __name__ == "__main__":
    app.run(debug=True)
