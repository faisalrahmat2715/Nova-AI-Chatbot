
from ml_chatbot import model, responses

# Test messages and expected intents
test_cases = [
    ("hello", "greeting"),
    ("how are you", "how_are_you"),
    ("what is python", "python"),
    ("explain AI", "ai"),
    ("thank you", "thanks"),
    ("goodbye", "goodbye")
]

print("===== Nova Chatbot Testing =====")

passed = 0
failed = 0

for message, expected_intent in test_cases:

    predicted_intent = model.predict([message])[0]

    if predicted_intent == expected_intent:
        print("PASS:", message)
        passed += 1
    else:
        print("FAIL:", message)
        print("Expected:", expected_intent)
        print("Predicted:", predicted_intent)
        failed += 1

print("\n===== Test Results =====")
print("Passed:", passed)
print("Failed:", failed)
print("Total:", len(test_cases))
