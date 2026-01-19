import streamlit as st
import os
import json

# הגדרת תיקיות לשמירה
SONGS_DIR = "my_songs"
AUDIO_DIR = "my_audio"
os.makedirs(SONGS_DIR, exist_ok=True)
os.makedirs(AUDIO_DIR, exist_ok=True)

st.set_page_config(page_title="מחברת השירים שלי", layout="wide")

# תפריט צדדי - ניהול שירים
st.sidebar.title("🎵 השירים שלי")
song_list = [f.replace(".json", "") for f in os.listdir(SONGS_DIR)]
new_song_name = st.sidebar.text_input("שם שיר חדש:")
if st.sidebar.button("צור שיר חדש"):
    if new_song_name:
        with open(f"{SONGS_DIR}/{new_song_name}.json", "w") as f:
            json.dump({"lyrics": "", "chords": ""}, f)
        st.rerun()

selected_song = st.sidebar.selectbox("בחר שיר לעריכה", song_list)

if selected_song:
    st.title(f"עורך: {selected_song}")
    
    # טעינת נתונים
    with open(f"{SONGS_DIR}/{selected_song}.json", "r") as f:
        data = json.load(f)

    # אזור כתיבה (מילים ואקורדים)
    lyrics = st.text_area("כתוב כאן מילים ואקורדים (למשל: [Am] שוב הלילה...)", 
                         value=data.get("lyrics", ""), height=300)

    # שמירה אוטומטית/בלחיצה
    if st.button("💾 שמור מילים"):
        with open(f"{SONGS_DIR}/{selected_song}.json", "w") as f:
            json.dump({"lyrics": lyrics}, f)
        st.success("השיר נשמר!")

    st.divider()

    # --- אזור אודיו ---
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎤 הקלטה חיה")
        audio_input = st.audio_input("הקלט רעיון חדש")
        if audio_input:
            with open(f"{AUDIO_DIR}/{selected_song}_live.wav", "wb") as f:
                f.write(audio_input.getbuffer())
            st.success("ההקלטה נשמרה!")

    with col2:
        st.subheader("📂 העלאת קובץ")
        uploaded_file = st.file_uploader("העלה הקלטה מהטלפון", type=["mp3", "wav", "m4a"])
        if uploaded_file:
            with open(f"{AUDIO_DIR}/{selected_song}_upload.{uploaded_file.name.split('.')[-1]}", "wb") as f:
                f.write(uploaded_file.getbuffer())
            st.success("הקובץ הועלה בהצלחה!")

    # השמעת הקלטות קיימות
    if os.path.exists(f"{AUDIO_DIR}/{selected_song}_live.wav"):
        st.audio(f"{AUDIO_DIR}/{selected_song}_live.wav")

    st.divider()

    # --- אזור AI (הכנה) ---
    st.subheader("🤖 עזרי כתיבה (AI)")
    if st.button("הצע חרוז לשורה האחרונה"):
        st.info("כאן נחבר את ה-API של OpenAI שינתח את הטקסט שלך")
