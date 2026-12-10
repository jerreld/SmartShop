"""
SmartShop - Rule-Based Customer Service Chatbot

Module: app.py
Purpose: Flask web server that shows the chat window and passes
customer messages to the chatbot logic in chatbot.py.

Run with:  python app.py   then open http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, jsonify
from chatbot import SmartShopChatBot

app = Flask(__name__)

# Create the bot once and reuse it. If chatbot.py still has a bug, keep the
# server running anyway so the chat window can still be worked on.
try:
    bot = SmartShopChatBot()
except Exception as error:
    print(f"Could not start the chatbot: {error}")
    bot = None


@app.route("/")
def home():
    """Show the chat window page."""
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    """Receive a customer message (JSON) and return the bot's reply (JSON)."""
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()

    if not message:
        return jsonify({"reply": "Please type a question so I can help you."})

    if bot is None:
        return jsonify({"reply": "Sorry, the chatbot isn't available right now. Please try again later."})

    try:
        reply = bot.chat(message)
    except Exception as error:  # keep the page working even if the logic has a bug
        print(f"Chatbot error: {error}")
        reply = "Sorry, something went wrong on our end. Please try again."

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
