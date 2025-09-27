import os
import whisper
import subprocess
import shutil

# Base folder = where this script lives
base_folder = os.path.dirname(os.path.abspath(__file__))

# Set folders inside the project
recordings_folder = os.path.join(base_folder, "recordings")
transcribed_folder = os.path.join(base_folder, "transcribed")
processed_folder = os.path.join(base_folder, "processed")

# Make sure the folders exist
os.makedirs(recordings_folder, exist_ok=True)
os.makedirs(transcribed_folder, exist_ok=True)
os.makedirs(processed_folder, exist_ok=True)

# Load Whisper model once (faster if transcribing many files)
model = whisper.load_model("small")

def transcribe(file_path):
    print(f"🎙️ Transcribing: {file_path} ...")
    
    # Run transcription
    result = model.transcribe(file_path)
    
    # Create output filename inside transcribed folder
    base_name = os.path.splitext(os.path.basename(file_path))[0]
    out_file = os.path.join(transcribed_folder, base_name + "_transcript.txt")
    
    # Save transcript
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(result["text"])
    
    print(f"✅ Saved transcript: {out_file}")
    
    # Move processed audio to 'processed' folder
    new_location = os.path.join(processed_folder, os.path.basename(file_path))
    shutil.move(file_path, new_location)
    print(f"📦 Moved original audio to: {new_location}")

if __name__ == "__main__":
    files = [f for f in os.listdir(recordings_folder) if f.lower().endswith((".mp3", ".wav", ".m4a"))]
    
    if not files:
        print("📂 No audio files found in recordings folder.")
    else:
        for filename in files:
            file_path = os.path.join(recordings_folder, filename)
            transcribe(file_path)
