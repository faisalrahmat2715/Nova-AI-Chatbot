
import nltk
import re

# Download required NLP data
nltk.download("stopwords", quiet=True)

from nltk.corpus import stopwords

stop_words = set(stopwords.words("english"))

def process_text(text):

    # Convert to lowercase
    text = text.lower()

    # Remove punctuation
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    # Split sentence into words
    words = text.split()

    # Remove common words
    filtered_words = [
        word for word in words
        if word not in stop_words
    ]

    return filtered_words


print("===== Nova NLP Text Processor =====")

while True:

    message = input("\nYou: ")

    if message.lower().strip() == "bye":
        print("Nova: Goodbye!")
        break

    result = process_text(message)

    print("Original message:", message)
    print("Processed words:", result)
