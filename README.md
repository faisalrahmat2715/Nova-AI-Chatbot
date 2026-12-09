
# Nova AI Chatbot 🤖

Nova is a machine-learning-based chatbot built using Python, Scikit-learn and Streamlit.

## Features

- Intent recognition using Machine Learning
- Text processing using TF-IDF
- Logistic Regression classifier
- Confidence-based responses
- Interactive Streamlit interface
- Conversation history
- Clear Chat functionality

## Technologies Used

- Python 3.12
- Scikit-learn
- Streamlit
- TF-IDF
- Logistic Regression

## Project Structure

AI_Chatbot/
- app.py
- ml_chatbot.py
- chatbot.py
- nlp_chatbot.py
- intent_chatbot.py
- test_chatbot.py
- README.md

## Installation

Install dependencies:

```bash
pip install streamlit scikit-learn
```

## Run the Application

```bash
python -m streamlit run app.py
```

## Machine Learning

Nova uses a TF-IDF vectorizer to convert text into numerical features and Logistic Regression to classify user messages into intents.

## Future Improvements

- Larger training dataset
- Better intent recognition
- More chatbot responses
- Improved conversation memory

## Author

Created as a beginner Machine Learning portfolio project.
