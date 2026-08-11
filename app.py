from flask import Flask, request, jsonify, send_from_directory
import sqlite3

app = Flask(__name__)


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    if not data:
        return jsonify({"reply": "Please enter your problem."})

    message = data.get("message", "").strip().lower()

    if not message:
        return jsonify({"reply": "Please enter your problem."})

    if message in ["hi", "hello", "hey"]:
        reply = "Hello! 👋 I am SmartServe. How can I help you?"

    elif "ac" in message or "air conditioner" in message:
        connection = sqlite3.connect("smartserve.db")
        cursor = connection.cursor()

        cursor.execute("""
            SELECT name, location, rating, price
            FROM providers
            WHERE service = 'AC Repair'
        """)

        providers = cursor.fetchall()
        connection.close()

        if providers:
            reply = "I found these AC repair providers:\n\n"

            for provider in providers:
                name, location, rating, price = provider
                reply += (
                    f"🔧 {name}\n"
                    f"📍 {location}\n"
                    f"⭐ Rating: {rating}\n"
                    f"💰 Visit charge: ₹{price}\n\n"
                )
        else:
            reply = "Sorry, currently no AC repair providers are available."

    elif "fridge" in message or "refrigerator" in message:
        reply = (
            "It looks like you need a refrigerator repair service. "
            "Please enter your location or pincode."
        )

    elif "washing machine" in message:
        reply = (
            "It looks like you need a washing machine repair service. "
            "Please enter your location or pincode."
        )

    elif "laptop" in message or "computer" in message:
        reply = (
            "It looks like you need a computer or laptop repair service. "
            "Please enter your location or pincode."
        )

    elif (
        "plumber" in message
        or "plumbing" in message
        or "water leak" in message
        or "pipe leak" in message
    ):
        reply = (
            "It looks like you need a plumbing service. "
            "Please enter your location or pincode."
        )

    elif (
        "electrician" in message
        or "electrical" in message
        or "fan" in message
        or "switch" in message
    ):
        reply = (
            "It looks like you need an electrical repair service. "
            "Please enter your location or pincode."
        )

    else:
        reply = (
            "Sorry, I could not understand your problem yet. "
            "Please try asking about AC repair, refrigerator repair, "
            "washing machine repair, laptop repair, plumbing, or electrical services."
        )

    return jsonify({"reply": reply})


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=False)
