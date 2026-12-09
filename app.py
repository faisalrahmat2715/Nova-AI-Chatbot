
import streamlit as st
from ml_chatbot import model, responses

st.set_page_config(
    page_title="Nova AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #101820;
}

h1 {
    color: #00D4FF;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #B0BEC5;
    font-size: 17px;
}

</style>
""", unsafe_allow_html=True)

st.title("🤖 Nova AI Chatbot")

st.markdown(
    '<p class="subtitle">Your intelligent ML-powered assistant</p>',
    unsafe_allow_html=True
)

st.divider()

# Sidebar
with st.sidebar:
    st.header("About Nova")
    st.write("Nova is a beginner-friendly chatbot built using Machine Learning.")
    st.write("**Technologies:**")
    st.write("- Python")
    st.write("- Scikit-learn")
    st.write("- TF-IDF")
    st.write("- Logistic Regression")
    
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Ask Nova something...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
        reply = responses["goodbye"]
    else:
        probabilities = model.predict_proba([user_input])[0]
        best_index = probabilities.argmax()
        confidence = probabilities[best_index]
        intent = model.classes_[best_index]

        if confidence < 0.25:
            reply = "I'm not sure I understand. Can you rephrase?"
        else:
            reply = responses[intent]

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    with st.chat_message("assistant"):
        st.write(reply)
