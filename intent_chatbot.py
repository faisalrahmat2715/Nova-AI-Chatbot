
import random

intents = {
    "greeting": {
        "keywords": ["hello", "hi", "hey"],
        "responses": [
            "Hello! How can I help?",
            "Hi! Nice to meet you.",
            "Hey! What would you like to learn?"
        ]
    },

    "ai": {
        "keywords": ["ai", "artificial intelligence"],
        "responses": [
            "AI stands for Artificial Intelligence.",
            "AI helps computers perform intelligent tasks."
        ]
    },

    "python": {
        "keywords": ["python", "programming"],
        "responses": [
            "Python is a popular programming language.",
            "Python is widely used in AI and ML."
        ]
    },

    "thanks": {
        "keywords": ["thanks", "thank you"],
        "responses": [
            "You're welcome!",
            "Happy to help!"
        ]
    },

    "goodbye": {
        "keywords": ["bye", "goodbye", "exit"],
        "responses": [
            "Goodbye! Have a great day!"
        ]
    }
}


def detect_intent(message):

    message = message.lower()

    for intent, data in intents.items():
        for keyword in data["keywords"]:
            if keyword in message.split():
                return intent

    return "unknown"


print("===== Nova Intent Recognition =====")
print("Type 'bye' to exit.")

while True:

    user_message = input("\nYou: ").strip()

    intent = detect_intent(user_message)

    if intent == "goodbye":
        print("Nova:", random.choice(
            intents["goodbye"]["responses"]
        ))
        break

    elif intent == "unknown":
        print("Nova: Sorry, I don't understand that yet.")

    else:
        response = random.choice(
            intents[intent]["responses"]
        )

        print("Detected Intent:", intent)
        print("Nova:", response)
