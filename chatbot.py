
import random

print("================================")
print("       Welcome to Nova AI")
print("================================")

responses = {
    "hello": [
        "Hello! How can I help you?",
        "Hi! Nice to meet you.",
        "Hey! What can I do for you?"
    ],
    "how are you": [
        "I am doing great!",
        "I'm working perfectly. Thanks!",
        "I'm ready to help you."
    ],
    "your name": [
        "My name is Nova.",
        "You can call me Nova AI."
    ],
    "python": [
        "Python is a powerful programming language.",
        "Python is widely used in AI and Machine Learning."
    ],
    "ai": [
        "AI means Artificial Intelligence.",
        "AI helps computers perform intelligent tasks."
    ],
    "help": [
        "Sure! Ask me something.",
        "I'm here to help!"
    ]
}

print("Nova: Hello! Type 'bye' to exit.")

while True:
    user_message = input("You: ").lower().strip()

    if user_message in ["bye", "exit", "quit"]:
        print("Nova: Goodbye! See you again.")
        break

    found = False

    for keyword, replies in responses.items():
        if keyword in user_message:
            print("Nova:", random.choice(replies))
            found = True
            break

    if not found:
        print("Nova: Sorry, I don't understand that yet.")

