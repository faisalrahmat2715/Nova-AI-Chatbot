
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

training_sentences = [
    "hello", "hi", "hey", "good morning",
    "hey there", "hello there", "hi there",
    "how are you", "how are things", "how is your day",
    "what is python", "tell me about python",
    "python programming", "why learn python",
    "what is artificial intelligence",
    "explain AI", "tell me about AI",
    "thank you", "thanks", "I appreciate it",
    "bye", "goodbye", "see you later"
]

training_labels = [
    "greeting", "greeting", "greeting", "greeting",
    "greeting", "greeting", "greeting",
    "how_are_you", "how_are_you", "how_are_you",
    "python", "python", "python", "python",
    "ai", "ai", "ai",
    "thanks", "thanks", "thanks",
    "goodbye", "goodbye", "goodbye"
]

model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(training_sentences, training_labels)

responses = {
    "greeting": "Hello! Nice to meet you.",
    "how_are_you": "I'm doing great! How can I help?",
    "python": "Python is widely used in AI and ML.",
    "ai": "Artificial Intelligence helps computers perform intelligent tasks.",
    "thanks": "You're welcome!",
    "goodbye": "Goodbye! Have a great day!"
}
