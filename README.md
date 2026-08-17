# 🎤 Speech Recognition & Text-to-Speech App

A simple and interactive **Speech Recognition and Text-to-Speech application** built using **Python and Streamlit**.

This project allows users to record audio and convert it into text, as well as enter text and convert it into speech.

## 🚀 Features

* 🎤 **Speech-to-Text** — Record your voice and convert it into text.
* 🔊 **Text-to-Speech** — Convert written text into spoken audio.
* 🖥️ **Interactive UI** — Built with Streamlit.
* 🎨 **Custom Styling** — Uses Streamlit columns, borders, colors, and custom text styling.
* ⚡ Simple and easy-to-use interface.

## 🛠️ Technologies Used

* **Python**
* **Streamlit**
* **SpeechRecognition**
* **pyttsx3**

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Divyams0895/speech_recognition.git
```

### 2. Navigate to the project folder

```bash
cd speech-recognition-app
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

The application will open in your browser.

## 🎯 How It Works

### Speech-to-Text

1. Click **Record Audio**.
2. Record your voice using the microphone.
3. Click **Convert to Text**.
4. The recorded speech is processed using the Speech Recognition library.
5. The recognized text is displayed on the screen.

### Text-to-Speech

1. Enter text into the text input.
2. Click **Convert to Speech**.
3. The application processes the text using `pyttsx3`.
4. The text is converted into speech.

## 📸 Application Preview

![Application Screenshot](Screenshot.png)

## 💡 Future Improvements

* 🌐 Support multiple languages.
* 🎙️ Improve microphone and audio handling.
* 💾 Allow users to download generated audio.
* 📝 Add an option to download recognized text.
* 🎨 Improve the user interface.
* 🤖 Integrate more advanced speech recognition models.

## 📚 Learning Outcomes

Through this project, I learned:

* How to build interactive applications with **Streamlit**.
* How to capture audio using `st.audio_input()`.
* How to process audio using **SpeechRecognition**.
* How to convert text into speech using **pyttsx3**.
* How to customize Streamlit layouts using columns and CSS.
* How to structure and publish a Python project on GitHub.

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome!

If you have an idea for improving this project, feel free to create an issue or submit a pull request.

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!

---

**Built with ❤️ using Python and Streamlit.**
