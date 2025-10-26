"""
Basic Chat Example

This example shows how to use the chatbot for a simple conversation.
It demonstrates the basic features of the chatbot including:
- Starting a conversation
- Getting responses
- Accessing chat history
"""

import streamlit as st
from conversational_chatbot_langchain.chat import initialize_chatbot, display_chat_history

# Initialize the chat interface
st.title("👋 Basic Chat Example")
st.write("This example shows a simple conversation with the chatbot.")

# Initialize the chatbot
chatbot = initialize_chatbot()

# Create the chat input
user_input = st.chat_input("Type your message here...")

if user_input:
    # Process the user's message
    response = chatbot.invoke({"input": user_input})
    
    # Display the updated chat
    display_chat_history()

# Add some example prompts for users to try
st.sidebar.markdown("""
## Try these examples:
1. "Hello! How are you today?"
2. "What can you help me with?"
3. "Tell me a fun fact about AI!"
""")