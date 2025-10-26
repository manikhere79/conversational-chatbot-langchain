# Technical Documentation: Application Flow and State Management

## 1. Application Entry Point and Initialization

### 1.1 Application Loading Sequence
```plaintext
streamlit_app.py
    └─> imports chat.py
        └─> main() function executes
            └─> Streamlit page initializes
```

### 1.2 Initialization Flow
1. **Environment Setup**
   ```python
   load_dotenv()  # Load environment variables
   genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))  # Configure Gemini
   ```

2. **Page Configuration**
   ```python
   st.set_page_config(
       page_title="Intelligent Chatbot",
       page_icon="🤖",
       layout="wide"
   )
   ```

3. **Session State Initialization**
   ```python
   if "conversation" not in st.session_state:
       st.session_state.conversation = initialize_chatbot()
   if "user_input" not in st.session_state:
       st.session_state.user_input = ""
   if 'messages' not in st.session_state:
       st.session_state.messages = []
   ```

## 2. Session State Management

### 2.1 Key Session State Variables
| Variable | Type | Purpose |
|----------|------|---------|
| `conversation` | RunnableWithMessageHistory | Stores the chatbot instance |
| `user_input` | str | Current input text |
| `messages` | list | Chat history for display |
| `message_history` | ChatMessageHistory | LangChain message history |

### 2.2 State Persistence
- Streamlit maintains session state across reruns
- State is unique per browser tab
- Cleared when browser tab closes or manually reset

## 3. User Input Processing Flow

### 3.1 Input Handling Sequence
```mermaid
sequenceDiagram
    participant U as User
    participant I as Input Field
    participant P as process_input()
    participant H as handle_input()
    participant C as Chatbot
    participant S as Session State

    U->>I: Types message
    I->>P: Triggers on_change
    P->>H: Calls handle_input()
    H->>C: Invokes chatbot
    C->>S: Updates message history
    S->>U: Displays response
```

### 3.2 Input Processing Steps
1. **Text Input Capture**
   ```python
   st.text_input(
       "Type your message here...",
       key="user_input",
       on_change=process_input
   )
   ```

2. **Process Input Function**
   ```python
   def process_input():
       if st.session_state.user_input.strip():
           user_message = st.session_state.user_input
           response = handle_input(user_message)
           if response:
               st.session_state.messages.append(("user", user_message))
               st.session_state.messages.append(("bot", response.content))
   ```

3. **Message Handling**
   ```python
   def handle_input(user_input: str):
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
   ```

## 4. Chat History Management

### 4.1 Dual History Systems
1. **Display History** (`st.session_state.messages`)
   - List of tuples: (message_type, content)
   - Used for UI rendering
   - Maintains message order

2. **LangChain History** (`ChatMessageHistory`)
   - Stores messages for context
   - Used by the AI model
   - Maintains conversation memory

### 4.2 History Synchronization
```python
def get_message_history():
    if "message_history" not in st.session_state:
        st.session_state.message_history = ChatMessageHistory()
    return st.session_state.message_history
```

## 5. Page Rendering and Updates

### 5.1 Render Sequence
1. **Initial Page Load**
   - Configure page settings
   - Initialize session state
   - Set up chat interface

2. **Message Display**
   ```python
   if st.session_state.messages:
       for msg_type, msg_content in st.session_state.messages:
           # Render messages with appropriate styling
   ```

3. **Style Application**
   - Custom CSS for dark theme
   - Message containers and formatting
   - Responsive layout

### 5.2 State Updates
- Streamlit reruns the script on:
  - User input
  - Button clicks
  - Session state changes
- Maintains scroll position
- Preserves chat history

## 6. Error Handling and Recovery

### 6.1 Error Management
```python
try:
    genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))
except Exception as e:
    st.error(f"Error initializing Gemini: {str(e)}")
    st.stop()
```

### 6.2 Recovery Options
1. **Clear Chat History**
   ```python
   if st.button("🗑️ Clear Chat History"):
       st.session_state.messages = []
       st.session_state.conversation = initialize_chatbot()
       st.session_state.message_history = ChatMessageHistory()
       st.rerun()
   ```

2. **Error Display**
   - User-friendly error messages
   - Graceful degradation
   - Recovery suggestions