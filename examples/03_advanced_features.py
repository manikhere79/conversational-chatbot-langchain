"""
Advanced Features Example

This example shows more advanced features of the chatbot including:
- Multi-turn conversations
- Complex queries
- Streaming responses
"""

import streamlit as st
from conversational_chatbot_langchain.chat import initialize_chatbot, display_chat_history

# Initialize the chat interface
st.title("🚀 Advanced Features Example")
st.write("Explore the more advanced capabilities of the chatbot.")

# Initialize the chatbot
chatbot = initialize_chatbot()

# Add feature demonstrations
st.markdown("""
### Advanced Features to Try:
1. **Multi-turn Conversations**: Ask follow-up questions about the same topic
2. **Complex Queries**: Ask the bot to explain complicated concepts
3. **Memory Usage**: Reference information from earlier in the conversation
""")

# Create the chat input
user_input = st.chat_input("Type your message here...")

if user_input:
    # Process the user's message
    response = chatbot.invoke({"input": user_input})
    
    # Display the updated chat
    display_chat_history()

# Add advanced prompt examples
st.sidebar.markdown("""
## Try these advanced prompts:

1. Multi-turn Example:
   - "What is artificial intelligence?"
   - "Can you give me an example?"
   - "How is that different from machine learning?"

2. Complex Query:
   - "Explain how a chatbot works, starting with the basics and then going into technical details"

3. Memory Test:
   - "I'm learning Python programming"
   - "What language did I mention I'm learning?"
   - "What are some good resources for learning it?"
""")