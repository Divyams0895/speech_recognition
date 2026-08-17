import pyttsx3
import streamlit as st
import speech_recognition as sr

st.set_page_config(
    page_title="Speech Recognition",
    page_icon="🔊",
    layout="wide"
)

st.title("🔊 Speech Recognition ")

st.markdown("""
<style>
[data-testid="stColumn"] {
    border: 2px solid #444;
    border-radius: 10px;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)


with col1:
    st.markdown(
        '<h2 style="font-size: 25px; color: #00BFFF;">Convert text to speech</h2>',
        unsafe_allow_html=True
    )

    text = st.text_input("📑 Enter a text")
    if st.button("🗣️ Convert to Speech"):
        if text:
            try:
                text_speech = pyttsx3.init()
                text_speech.say(text)
                text_speech.runAndWait()
                text_speech.stop()

                st.success("Text to speech conversion completed!")
            except Exception as e:
                st.error(f"Error {e}")

        else:
            st.warning("Please enter some text")

    if st.button("👱🏻‍♀️ Click for Female Voice"):
        if text:
            try:
                text_speech = pyttsx3.init()
                voices = text_speech.getProperty('voices')
                text_speech.setProperty('voice',voices[1].id)
                text_speech.say(text)
                text_speech.runAndWait()
                text_speech.stop()

                st.success("Text to speech conversion completed!")
            except Exception as e:
                st.error(f"Error {e}")

        else:
            st.warning("Please enter some text")

with col2:
    st.markdown(
        '<h2 style="font-size: 25px; color: #00BFFF;">Convert speech to text</h2>',
        unsafe_allow_html=True
    )
    audio = st.audio_input("🎤 Enter a audio")

    if st.button("📑 Convert to Text"):
        if audio is not None:

            # Save Streamlit audio to a temporary WAV file
            with open("audio.wav", "wb") as f:
                f.write(audio.getbuffer())

            r = sr.Recognizer()
            # Read the recorded audio
            try:
                with sr.AudioFile("audio.wav") as source:
                    audio_m = r.record(source)

                # Convert speech to text
                text = r.recognize_google(audio_m)

                st.success("Recognized voice is: ")
                st.write(text)

            except sr.UnknownValueError:
                st.error("Sorry, I couldn't understand the audio.")

            except sr.RequestError as e:
                st.error(f"Google Speech Recognition error: {e}")

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please record some audio first.")




