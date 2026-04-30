import subprocess
import os

def get_audio(input_file, output_file="output/audio.wav"):
    

    """ Set audio rate to 16k and mono channel for better compatibility with AI models """
    os.makedirs("output", exist_ok=True)

    ext = os.path.splitext(input_file)[1].lower()

    if ext == ".wav":
        print(f"[Audio Extraction] Audio file detected: {input_file}")
        return input_file

    print(f"[Audio Extraction] Extracting audio from: {input_file}")
    subprocess.run([
        "ffmpeg",
        "-i", input_file,   
        "-ar", "16000",     
        "-ac", "1",         
        "-y",               
        output_file
    ])

    print(f"[Audio Extraction] Audio saved to: {output_file}")
    return output_file
