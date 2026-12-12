import firebase_admin
from firebase_admin import credentials
from firebase_admin import db
from firebase_admin import firestore
from datetime import datetime
import streamlit as st
import json

firebase_credentials = json.loads(st.secrets["FIREBASE_SERVICE_ACCOUNT"])
cred = credentials.Certificate(firebase_credentials)

if not firebase_admin._apps:
    firebase_admin.initialize_app(cred, {
        "databaseURL": st.secrets["FIREBASE_DATABASE_URL"]
    })

#https://console.firebase.google.com/project/kevin-weather-chatbot/database/kevin-weather-chatbot-default-rtdb/data/~2F?fb_gclid=CjwKCAiA2-7YBhAJEiwAsJQcKaE8bZ-VjNZ_dFxT31mD70SFwT4KApSI8BCsGWZxSGoVEQNIFpjTihoCmz0QAvD_BwE&fb_utm_campaign=Cloud-SS-DR-Firebase-FY26-global-gsem-1713590&fb_utm_content=text-ad&fb_utm_medium=cpc&fb_utm_source=google&fb_utm_term=KW_firebase%20console
firestore_database = firestore.client()


# Function 1: Save chat information
def save_chat(prompt, response):
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    chat_data = {
        "UserPrompt": prompt,
        "ChatbotResponse": response,
        "CurrentTime": current_time
    }

    # Save to Realtime Database
    realtime_database = db.reference("chat_history")
    realtime_database.push(chat_data)

    # Save to Firestore Database
    firestore_database.collection("chat_history").add(chat_data)

    print("Chat information saved to Firebase")