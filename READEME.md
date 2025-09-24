# 🎙️ Speech-to-Text Transcriber (Offline Whisper)

This is a simple Python script that automatically transcribes audio recordings into text using [OpenAI Whisper](https://github.com/openai/whisper).  
It runs **completely offline** on your computer — no internet connection required once installed.

---

## ⚡ Features
- Drop audio files into a `recordings/` folder
- Automatically transcribes `.mp3`, `.wav`, `.m4a`
- Saves results as `.txt` files inside `transcribed/`
- Opens transcripts in TextEdit (optonal)
- Moves processed audio into a `processed/` folder so you don’t re-transcribe the same file

---

## 🛠️ Setup

1. Clone this repo:
   ```bash
   git clone git@github.com:ShaphC/transcribe_speech.git
   cd transcribe_speech


## Create a Virtual environment
python3 -m venv venv

(On Windows): source venv/Scripts/activate

(On MAC): source venv/bin/activate


## Install Dependencies
pip install -r requirements.txt


## (Mac users) Install ffmpeg if you don’t have it:
brew install ffmpeg