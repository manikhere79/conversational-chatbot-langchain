"""
Memory Test Example

This example demonstrates how the chatbot remembers information
from previous messages in the conversation.
"""

import streamlit as st
from conversational_chatbot_langchain.chat import initialize_chatbot, display_chat_history

# Initialize the chat interface
st.title("🧠 Memory Test Example")
st.write("Test how the chatbot remembers information from your conversation.")

# Initialize the chatbot
chatbot = initialize_chatbot()

# Add instructions
st.markdown("""
### Try this sequence:
1. Tell the bot your name
2. Tell it your favorite color
3. Ask it to recall your name
4. Ask about your favorite color
""")

# Create the chat input
user_input = st.chat_input("Type your message here...")

if user_input:
    # Process the user's message
    response = chatbot.invoke({"input": user_input})
    
    # Display the updated chat
    display_chat_history()

# Add example conversation flow
st.sidebar.markdown("""
## Sample Conversation:
1. "Hi, my name is Alice"
2. "My favorite color is blue"
3. "What's my name?"
4. "What's my favorite color?"
""")