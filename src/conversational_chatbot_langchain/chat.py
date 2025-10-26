"""
Intelligent Chatbot with Memory - Main Implementation

This module contains the core chatbot functionality, implementing a conversational AI
using LangChain and Google's Gemini Pro model. The chatbot can remember conversation
history and provide context-aware responses.

Key Components:
- Streamlit: Handles the web interface
- LangChain: Manages the chat logic and memory
- Google Gemini Pro: Provides the AI capabilities

Author: Your Name
Date: October 2025
"""

# Import necessary libraries
# UI and configuration
import streamlit as st  # Web interface
import os  # Operating system utilities
from dotenv import load_dotenv  # Environment variable management
import google.generativeai as genai  # Google's AI API
from typing import List  # Type hints for better code documentation

# LangChain components for building the chatbot
from langchain_core.messages import HumanMessage, AIMessage  # Message types
from langchain_core.prompts import MessagesPlaceholder, ChatPromptTemplate  # Template management
from langchain_google_genai import ChatGoogleGenerativeAI  # Gemini integration
from langchain_community.chat_message_histories import ChatMessageHistory  # Chat memory
from langchain_core.runnables import RunnableWithMessageHistory  # Chain composition
from operator import itemgetter  # Utility for data handling

def get_message_history():
    """
    Get or create a chat history for storing conversations.
    
    This function manages the chat history in Streamlit's session state,
    ensuring that conversations persist during the session.
    
    Returns:
        ChatMessageHistory: An object that stores all messages in the conversation
    """
    if "message_history" not in st.session_state:
        st.session_state.message_history = ChatMessageHistory()
    return st.session_state.message_history

def initialize_chatbot():
    """
    Set up the chatbot with all necessary components.
    
    This function creates a complete chatbot by:
    1. Setting up the AI model (Gemini Pro)
    2. Creating a template for chat messages
    3. Building a chain to process messages
    4. Adding memory capabilities
    
    The steps explained:
    - We create an AI model with specific settings (temperature controls creativity)
    - We make a template that includes chat history and new messages
    - We connect everything together into a conversation chain
    
    Returns:
        RunnableWithMessageHistory: A ready-to-use chatbot that can remember conversations
    """
    # Step 1: Initialize the AI model (Gemini Pro)
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-pro",  # The specific AI model to use
        temperature=0.7,         # Controls creativity (0.0 = focused, 1.0 = creative)
        verbose=True            # Print detailed information for debugging
    )
    
    # Step 2: Create a template for how messages should be formatted
    prompt = ChatPromptTemplate.from_messages([
        MessagesPlaceholder(variable_name="history"),  # Place for chat history
        ("human", "{input}")                          # Place for new messages
    ])
    
    # Step 3: Connect the template and AI model
    chain = prompt | llm  # The | operator means "send output to"
    
    # Step 4: Add memory capabilities to remember conversation history
    conversation = RunnableWithMessageHistory(
        chain,                          # Our processing chain
        lambda session_id: get_message_history(),  # Function to get history
        input_messages_key="input",     # Where to find new messages
        history_messages_key="history"  # Where to store history
    )
    
    return conversation

def display_chat_history():
    """
    Show the chat conversation in the Streamlit interface.
    
    This function:
    1. Checks if there are any messages in the chat history
    2. Displays each message with appropriate styling
    3. Shows user messages and AI responses differently
    
    The chat is displayed in a clean, easy-to-read format with:
    - User messages aligned to the right with a blue background
    - AI responses aligned to the left with a dark background
    - Clear separation between messages
    """
    if "message_history" in st.session_state:
        for message in st.session_state.message_history.messages:
            if isinstance(message, HumanMessage):
                st.markdown(f"**You:** {message.content}")
            elif isinstance(message, AIMessage):
                st.markdown(f"**Bot:** {message.content}")

def handle_input(user_input: str):
    """Handle user input and generate response"""
    try:
        with st.spinner("Thinking..."):
            response = st.session_state.conversation.invoke(
                {"input": user_input},
                {"configurable": {"session_id": "default"}}
            )
        return response
    except Exception as e:
        st.error(f"Error processing your request: {str(e)}")
        return None

def main():
    # Load environment variables
    load_dotenv()
    
    # Initialize Google Gemini
    try:
        genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))
    except Exception as e:
        st.error(f"Error initializing Gemini: {str(e)}")
        st.stop()
    
    # Configure page settings
    st.set_page_config(
        page_title="Intelligent Chatbot",
        page_icon="🤖",
        layout="wide"
    )

    # Configure theme
    st.markdown("""
        <style>
            .stApp {
                background-color: #0E1117;
                color: white;
            }
            .stTextInput > div > div > input {
                background-color: #262730;
                color: white;
            }
            .stMarkdown {
                color: white;
            }
            .chat-message {
                padding: 1rem;
                border-radius: 0.5rem;
                margin-bottom: 1rem;
            }
            .user-message {
                background-color: #262730;
            }
            .bot-message {
                background-color: #1E1E1E;
            }
        </style>
    """, unsafe_allow_html=True)
    
    # Set up session state
    if "conversation" not in st.session_state:
        st.session_state.conversation = initialize_chatbot()
    if "user_input" not in st.session_state:
        st.session_state.user_input = ""
    
    # Initialize message history
    message_history = get_message_history()

    # Application title
    st.title("🤖 Intelligent Chatbot")
    st.markdown("A conversational AI that remembers your chat history")

    # Add a clear button in the sidebar
    with st.sidebar:
        if st.button("🗑️ Clear Chat History"):
            st.session_state.messages = []
            st.session_state.conversation = initialize_chatbot()
            st.session_state.message_history = ChatMessageHistory()
            st.rerun()

    # Initialize the message state if not exists
    if 'messages' not in st.session_state:
        st.session_state.messages = []

    def process_input():
        if st.session_state.user_input.strip():
            user_message = st.session_state.user_input
            response = handle_input(user_message)
            if response:
                st.session_state.messages.append(("user", user_message))
                st.session_state.messages.append(("bot", response.content))

    # Chat interface
    st.text_input(
        "Type your message here...",
        key="user_input",
        on_change=process_input
    )

    # Display chat messages
    if st.session_state.messages:
        for msg_type, msg_content in st.session_state.messages:
            if msg_type == "user":
                with st.container():
                    st.markdown(f"""<div class="chat-message user-message">
                                  ✏️ **You:** {msg_content}</div>""", 
                              unsafe_allow_html=True)
            else:
                with st.container():
                    st.markdown(f"""<div class="chat-message bot-message">
                                  🤖 **Bot:** {msg_content}</div>""", 
                              unsafe_allow_html=True)