import streamlit as st

# Predefined responses
RESPONSES = {
    "hi": "Hello there! 👋",
    "hello": "Hi! How are you today?",
    "bye": "Goodbye! Take care 😊",
}

st.title("🗨️ Basic Hi & Hello Chatbot, Created by Nikhil")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Input box
user_input = st.text_input("You:", "")

if st.button("Send") and user_input.strip():
    # Save user input
    st.session_state.messages.append(("You", user_input))

    # Generate bot response
    response = RESPONSES.get(user_input.lower(), "I don't understand 🤔")
    st.session_state.messages.append(("Bot", response))

# Display chat
for sender, msg in st.session_state.messages:
    if sender == "You":
        st.markdown(f"**{sender}:** {msg}")
    else:
        st.markdown(f"<span style='color:green'>**{sender}:** {msg}</span>", unsafe_allow_html=True)
