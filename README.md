# 🎙️ Jarvis Voice Assistant in Python

A simple voice-controlled assistant built using Python that can open popular websites like Google, YouTube, Facebook, Instagram, and LinkedIn using voice commands.

## 🚀 Features

- Wake word detection using **"Jarvis"**
- Voice recognition using the **SpeechRecognition** library
- Text-to-speech responses using **pyttsx3**
- Open websites through voice commands
- Simple and beginner-friendly Python project

---

## 🛠️ Technologies Used

- Python 3
- SpeechRecognition
- Pyttsx3
- Webbrowser Module
- PyAudio

---

## 📂 Project Structure

```text
Jarvis-Voice-Assistant/
│
├── main.py
├── musicLibrary.py
├── README.md
└── requirements.txt
```

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Jarvis-Voice-Assistant.git
cd Jarvis-Voice-Assistant
```

### 2. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

#### Windows

```bash
venv\Scripts\activate
```

#### Linux/Mac

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install SpeechRecognition pyttsx3 pyaudio pocketsphinx
```

---

## ▶️ Run the Project

```bash
python main.py
```

The assistant will say:

```text
Initializing Jarvis.....
```

Then say:

```text
Jarvis
```

After activation, give commands like:

- Open Google
- Open YouTube
- Open Facebook
- Open Instagram
- Open LinkedIn

---

## 🎤 Supported Voice Commands

| Voice Command | Action |
|--------------|---------|
| Open Google | Opens Google |
| Open YouTube | Opens YouTube |
| Open Facebook | Opens Facebook |
| Open Instagram | Opens Instagram |
| Open LinkedIn | Opens LinkedIn |

---

## 💡 Example

```text
You: Jarvis
Jarvis: Ya
You: Open Google
```

Google will open in your default browser.

---

## 🔧 Future Improvements

- Play music using voice commands
- Open desktop applications
- Search anything on Google
- Weather information
- AI chatbot integration
- Send emails and messages
- Add more voice commands

---

## ⚠️ Note

Make sure your microphone is connected and permissions are enabled.

If you face issues while installing PyAudio:

### Windows

```bash
pip install pipwin
pipwin install pyaudio
```

---

## 🤝 Contributing

Contributions are welcome. Feel free to fork this repository and submit a pull request.

---

## 📜 License

This project is open source and available under the MIT License.

---

## 👨‍💻 Author

**Rohan Patil**

- GitHub: https://github.com/rohan-p8

⭐ If you like this project, don't forget to star the repository!