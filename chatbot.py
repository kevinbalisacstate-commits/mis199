import streamlit as st
from weather_api import search_weather, display_results
from firebase_database import save_chat

st.title("🌤 Sunny Weather Assistant")
st.caption("Hi! I'm Sunny. Ask me about the current weather in any location.")

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display the existing conversation history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Handle new user input
if prompt := st.chat_input("Type a location..."):
    # Display and save the user's message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call the API and generate a bot reply
    weather = search_weather(prompt)

    if weather:
        weather_results = display_results(weather)

        temperature = weather["main"]["temp"]

        recommendation = "The temperature looks moderate, but you should still check the conditions before heading outside."

        if temperature <= 50:
            recommendation = "It looks chilly outside, so you may want to bring a jacket."

        if temperature >= 85:
            recommendation = "It looks warm outside, so remember to stay cool and drink water."

        reply = (
            f"Hi! I'm Sunny, your weather assistant. Here is the current weather for **{prompt}**.\n\n"
            f"{weather_results}\n\n"
            f"**Sunny's Suggestion:** {recommendation}"
        )

    else:
        reply = f"Sorry, I couldn't find anything for **'{prompt}'**. Try another location!"

    # Save user prompt and chatbot response to Firebase
    save_chat(prompt, reply)
    # Display and save the bot's reply
    st.session_state.messages.append({"role": "assistant", "content": reply})

    with st.chat_message("assistant"):
        st.markdown(reply)

#Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

    #Run this in termiaml, otherwise its not going to work

    #streamlit run /Users/kevinbali/PyCharmMiscProject/WeatherChatbot/chatbot.py

    #Run inside folder: cd /Users/kevinbali/PyCharmMiscProject/WeatherChatbot
    #streamlit run chatbot.py