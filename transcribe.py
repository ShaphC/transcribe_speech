import sys
import whisper
import os
import subprocess

def transcribe(file_path):
    # Load Whisper model (small = good speed/accuracy balance)
    model = whisper.load_model("small")
    print(f"Transcribing: {file_path} ...")
    
    # Run transcription
    result = model.transcribe(file_path)
    
    # Save output to .txt
    base = os.path.splitext(file_path)[0]
    out_file = base + "_transcript.txt"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(result["text"])
    
    print(f"✅ Transcription complete! Saved as: {out_file}")
    
    # Open transcript in TextEdit
    # Uncomment this if you want it to open the file after transcribing
    # subprocess.run(["open", "-a", "TextEdit", out_file])

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Drag and drop an audio file onto this script, or run: python3 transcribe.py yourfile.mp3")
    else:
        transcribe(sys.argv[1])
