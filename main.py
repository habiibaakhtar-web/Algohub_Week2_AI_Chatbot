import streamlit as st
import json
import os
import time
import requests
# Load Chat History
def load_chats():

    if os.path.exists("chat_history.json"):

        with open("chat_history.json", "r") as file:

            return json.load(file)

    return {}
# Save Chat History
def save_chats():

    with open("chat_history.json", "w") as file:

        json.dump(st.session_state.chats, file, indent=4)


# Page Configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide"
)
# Session State
if "chats" not in st.session_state:
    st.session_state.chats = load_chats()

if "current_chat" not in st.session_state:
    st.session_state.current_chat = None

# Sidebar
with st.sidebar:

    st.title("⚙️ Settings")

    # New Chat Button
    if st.button("➕ New Chat"):

        st.session_state.current_chat = None
        st.rerun()

    st.divider()

    st.subheader("💬 Chats")

    # Display all saved chats
    for chat in st.session_state.chats:

        col1, col2, col3 = st.columns([4,1,1])

        with col1:

            if st.button(chat, key=f"open_{chat}"):

                st.session_state.current_chat = chat
                st.rerun()
        with col2:

            with st.popover("✏️"):

                new_name = st.text_input(
            "New Chat Name",
            value=chat,
            key=f"rename_input_{chat}"
        )

                if st.button("Save", key=f"save_{chat}"):

                    # Remove extra spaces from the new name
                    new_name = new_name.strip()

# Check that the new name is not empty
                    if new_name:

    # Only rename if the name is different
                        if new_name != chat:

        # Create a new key with the old chat messages
                            st.session_state.chats[new_name] =  st.session_state.chats[chat]

        # Delete the old key
                            del st.session_state.chats[chat]

        # Update the current chat
                            if st.session_state.current_chat == chat:
                                 st.session_state.current_chat = new_name

        # Save changes to JSON
                            save_chats()

        # Refresh the app
                            st.rerun()

        with col3:

        #with col2:

            if st.button("🗑️", key=f"delete_{chat}"):

                del st.session_state.chats[chat]

                save_chats()

                if st.session_state.current_chat == chat:

                    st.session_state.current_chat = None

                st.rerun()

    st.divider()

    # System Prompt
    system_prompt = st.text_area(
        "System Prompt",
        value="You are a helpful AI assistant.",
        height=120
    )

    # Temperature
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1
    )

    # Max Tokens
    max_tokens = st.slider(
        "Max Tokens",
        min_value=100,
        max_value=1000,
        value=500,
        step=100
    )
# Main Page
st.title("🤖 AI Chatbot")
st.write("Welcome! Start chatting below.")
# Display Current Chat
if st.session_state.current_chat:

    for message in st.session_state.chats[st.session_state.current_chat]:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])
# Chat Input
user_message = st.chat_input("Type your message...")
# When User Sends a Message
if user_message:

    # Create a new chat if none exists
    if st.session_state.current_chat is None:

        title = " ".join(user_message.split()[:4])

        st.session_state.current_chat = title

        st.session_state.chats[title] = []

    # Save User Message
    st.session_state.chats[st.session_state.current_chat].append(
        {
            "role": "user",
            "content": user_message
        }
    )

    # Get AI Response
    response = requests.post(
    "http://127.0.0.1:8000/chat",
    json={
        "user_prompt": user_message,
        "system_prompt": system_prompt,
        "temperature": temperature,
        "max_tokens": max_tokens
    }
)

    answer = response.json()["response"]
    with st.chat_message("assistant"):

        message_placeholder = st.empty()
    # Variable to store the streamed text
    full_response = ""

# Split the answer into words
    for word in answer.split():

    # Add one word at a time
        full_response += word + " "

    # Update the same chat bubble
        message_placeholder.markdown(full_response + "▌")

    # Small delay to simulate typing
        time.sleep(0.05)

# Show the final response without the cursor
    message_placeholder.markdown(full_response)

    # Save AI Response
    st.session_state.chats[st.session_state.current_chat].append(
        {
            "role": "assistant",
            "content": full_response
        }
    )

    # Save chats into JSON file
    save_chats()

    st.rerun()