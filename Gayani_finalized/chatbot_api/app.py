import time
from flask_cors import CORS
from flask import Flask, request, jsonify
from rasa.core.agent import Agent
from rasa.core.utils import EndpointConfig
import rasa
import yaml
import os
from pymongo import MongoClient
from bson.objectid import ObjectId
import asyncio

# Flask app setup
app = Flask(__name__)

CORS(app)

# Paths to Rasa files
nlu_file = "rasa_model/nlu.yml"
domain_file = "rasa_model/domain.yml"
stories_file = "rasa_model/stories.yml"

# MongoDB setup
client = MongoClient("mongodb://localhost:27017/")
db = client["car_modification_parts_web"]
user_messages_collection = db["user_messages"]
message_count_collection = db["message_count"]

# Load the trained Rasa agent
agent = None


# Load the agent function
def load_agent():
    global agent
    try:
        agent = Agent.load("rasa_model/models", action_endpoint=EndpointConfig("http://localhost:5055/webhook"))
        print("Agent loaded successfully!")
    except Exception as e:
        print(f"Error loading agent: {e}")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    user_id = request.json.get("user_id")  # unique user ID to track messages

    # Store the message in MongoDB
    user_messages_collection.insert_one({
        "user_id": user_id,
        "message": user_message,
        "timestamp": time.time()
    })

    # Track the number of messages for the user
    message_count = message_count_collection.find_one({"user_id": user_id})
    if not message_count:
        message_count_collection.insert_one({"user_id": user_id, "count": 1})
    else:
        message_count_collection.update_one({"user_id": user_id}, {"$inc": {"count": 1}})

    # Get the current message count
    message_count = message_count_collection.find_one({"user_id": user_id})["count"]

    # If the user has sent 10 messages, retrain the model
    if message_count >= 10:
        retrain_model(user_id)

    # Initialize the response variable
    response = ""

    if agent:
        try:
            # Await the asynchronous Rasa agent's response using asyncio
            response = asyncio.run(agent.handle_text(user_message))
        except Exception as e:
            response = f"Error handling message: {str(e)}"

        return jsonify({"response": response})
    else:
        return jsonify({"error": "Agent not loaded!"}), 500


# Route for adding new examples and retraining the model
@app.route("/add_example", methods=["POST"])
def add_example():
    try:
        # Get new example from the user
        new_example = request.json.get("example")
        intent = request.json.get("intent")

        if new_example and intent:
            # Load existing nlu.yml
            with open(nlu_file, 'r') as file:
                nlu_data = yaml.safe_load(file)

            # Add the new example to the correct intent
            for intent_data in nlu_data['nlu']:
                if intent_data['intent'] == intent:
                    intent_data['examples'].append(new_example)
                    break
            else:
                # If the intent doesn't exist, create a new entry
                nlu_data['nlu'].append({"intent": intent, "examples": [new_example]})

            # Save the updated nlu.yml file
            with open(nlu_file, 'w') as file:
                yaml.dump(nlu_data, file)

            # Retrain the model with new data
            retrain_model()

            return jsonify({"message": "Example added successfully and model retrained!"})

        else:
            return jsonify({"error": "Invalid example or intent!"}), 400

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Function to retrain the Rasa model with updated data
def retrain_model(user_id=None):
    try:
        # Train the model using the latest data
        print("Training the model with new examples...")
        os.system('rasa train')  # This will run the Rasa training command
        print("Model trained successfully!")

        # Reload the trained agent
        load_agent()

        # Reset message count for the user after retraining
        if user_id:
            message_count_collection.update_one({"user_id": user_id}, {"$set": {"count": 0}})

    except Exception as e:
        print(f"Error retraining the model: {e}")


# Load agent when the Flask app starts
load_agent()

if __name__ == "__main__":
    app.run(debug=True, port=5002)
