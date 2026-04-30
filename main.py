import os
from modules import *

CONFIG = {
    "input_file":         "input/video.mp4",  
    "target_language":    "hi",               
    "hf_token":           os.getenv("HUGGINGFACE_TOKEN"),    
    "elevenlabs_api_key": os.getenv("ELEVENLABS_API_KEY"),   
    "whisper_model":      "base",             
}

def run_pipeline(config):
    print("\n" + "="*50)
    print("  AI Audio Dubbing Platform")
    print("="*50 + "\n")

    #Audio Extraction
    print("📥 Step 1: Audio Extraction")
    audio_file = get_audio(
        config["input_file"],
        output_file="output/audio.wav"
    )

    #Noise Suppression
    print("\n🔇 Step 2: Noise Suppression")
    clean_file = suppress_noise(
        audio_file,
        output_file="output/clean_audio.wav"
    )

    #Speaker Diarization
    print("\n🎙️  Step 3: Speaker Diarization")
    segments = diarize_audio(
        clean_file,
        hf_token=config["hf_token"]
    )

    #ASR (Speech to Text)
    print("\n📝 Step 4: ASR - Speech to Text")
    transcriptions = transcribe_audio(
        clean_file,
        segments,
        model_size=config["whisper_model"]
    )

    #Translation
    print("\n🌐 Step 5: Translation")
    translations = translate_text(
        transcriptions,
        target_language=config["target_language"]
    )

    #Voice Cloning / TTS
    print("\n🎭 Step 6: Voice Cloning / TTS")
    dubbed_segments = clone_voice(
        translations,
        clean_file,
        elevenlabs_api_key=config["elevenlabs_api_key"]
    )

    #Audio Alignment
    print("\n⏱️  Step 7: Audio Alignment")
    output_file = align_audio(
        dubbed_segments,
        clean_file,
        output_file="output/dubbed_output.wav"
    )

    print("\n" + "="*50)
    print(" Dubbing Complete!")
    print(f"   Output saved to: {output_file}")
    print("="*50 + "\n")

    return output_file

if __name__ == "__main__":
    os.makedirs("output", exist_ok=True)
    os.makedirs("input",  exist_ok=True)
    run_pipeline(CONFIG)
