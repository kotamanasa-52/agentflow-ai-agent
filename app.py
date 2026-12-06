import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

from agent import run_agent
from database import init_db, save_chat, get_chat_history

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

# Initialize database
init_db()


@app.route("/")
def home():
    history = get_chat_history()
    return render_template("index.html", history=history)


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({"error": "Please enter a message."}), 400

        save_chat("user", user_message)

        result = run_agent(user_message)

        save_chat("assistant", result["response"])

        return jsonify(result)

    except Exception as error:
        print("App error:", error)
        return jsonify({
            "error": "Something went wrong. Please try again."
        }), 500


@app.route("/clear", methods=["POST"])
def clear_history():
    from database import get_connection

    conn = get_connection()
    conn.execute("DELETE FROM chat_history")
    conn.commit()
    conn.close()

    return jsonify({"message": "Chat history cleared."})


if __name__ == "__main__":
    app.run(debug=True)