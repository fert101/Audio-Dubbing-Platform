import whisper
import soundfile as sf
import numpy as np

def extract_segment(audio_file, start_time, end_time):
    """Helper: extracts a specific time segment from audio file"""
    audio, rate = sf.read(audio_file)
    start_idx = int(start_time * rate)
    end_idx   = int(end_time * rate)
    segment   = audio[start_idx:end_idx]
    temp_path = "output/temp_segment.wav"
    sf.write(temp_path, segment, rate)
    return temp_path

def transcribe_audio(input_file, segments, model_size="base"):
    """
    Step 4 - Automatic Speech Recognition (ASR)
    Converts speech to text using Whisper.
    Processes only speech segments (not silence).
    Builds spectrogram from audio → extracts patterns → forms text.
    """
    print(f"[ASR] Loading Whisper model: {model_size}")

    # load pretrained whisper model
    # sizes: tiny, base, small, medium, large
    model = whisper.load_model(model_size)

    transcriptions = []

    for segment in segments:
        print(f"  → Transcribing {segment['speaker']}: {segment['start_time']}s to {segment['end_time']}s")

        # extract only this speaker's segment
        segment_file = extract_segment(
            input_file,
            segment["start_time"],
            segment["end_time"]
        )

        # whisper: audio → spectrogram → patterns → text
        result = model.transcribe(segment_file)

        transcriptions.append({
            "speaker":    segment["speaker"],
            "start_time": segment["start_time"],
            "end_time":   segment["end_time"],
            "text":       result["text"].strip()
        })

        print(f"     Text: {result['text'].strip()}")

    print(f"[ASR] Transcribed {len(transcriptions)} segments")
    return transcriptions
