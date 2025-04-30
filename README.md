# 🎧 Whisper-based Audio Transcription App (Version 1)

This prototype allows users to upload an audio file (MP3/WAV) or use the microphone to transcribe speech into text using OpenAI's Whisper model.

## 🚀 Features

- 🎙️ Audio Input via mic or upload
- 🧠 Uses Whisper (tiny) model
- 📄 Simple text output
- 🌐 Gradio-based UI

## 🛠️ Setup Instructions

```bash
git clone https://github.com/yourusername/audio_transcription_v1.git
cd audio_transcription_v1
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## ▶️ How to Run

```bash
python app.py
```

Then open your browser to http://127.0.0.1:7860/

## 📁 File Structure

```
audio_transcription_v1/
├── app.py
├── requirements.txt
├── README.md
└── license.txt
```
