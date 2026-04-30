import requests
import soundfile as sf
import os

def extract_segment(audio_file, start_time, end_time, speaker):
    """Helper: extracts speaker audio segment for voice cloning"""
    audio, rate = sf.read(audio_file)
    start_idx   = int(start_time * rate)
    end_idx     = int(end_time * rate)
    segment     = audio[start_idx:end_idx]
    path        = f"output/voice_sample_{speaker}.wav"
    sf.write(path, segment, rate)
    return path

def create_voice_clone(api_key, audio_file, speaker_name):
    """
    Sends speaker's voice sample to ElevenLabs.
    ElevenLabs extracts voiceprint and returns voice_id.
    voice_id = unique ID representing speaker's voiceprint.
    """
    url     = "https://api.elevenlabs.io/v1/voices/add"
    headers = {"xi-api-key": api_key}
    files   = {"files": open(audio_file, "rb")}
    data    = {"name": speaker_name}

    response = requests.post(url, headers=headers, files=files, data=data)
    voice_id = response.json()["voice_id"]

    print(f"     Voice cloned! ID: {voice_id}")
    return voice_id

def generate_speech(api_key, voice_id, text):
    """
    Combines voiceprint (voice_id) + translated text.
    ElevenLabs builds spectrogram from text,
    applies voiceprint on spectrogram,
    converts to audio numbers → speech.
    """
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

    headers = {
        "xi-api-key":   api_key,
        "Content-Type": "application/json"
    }

    data = {
        "text":     text,
        "model_id": "eleven_multilingual_v2"  # supports all languages
    }

    response = requests.post(url, headers=headers, json=data)
    return response.content

def clone_voice(translations, clean_audio, elevenlabs_api_key):
    """
    Step 6 - Voice Cloning / TTS
    For each speaker:
    1. Extract their voice sample
    2. Clone their voice (get voiceprint)
    3. Generate dubbed speech using voiceprint + translated text
    """
    print(f"[Voice Cloning] Processing {len(translations)} segments")

    dubbed_segments = []
    voice_cache     = {}  # cache voice_id per speaker (avoid re-cloning)

    for i, segment in enumerate(translations):
        speaker = segment["speaker"]
        print(f"  → Processing {speaker}: '{segment['translated_text']}'")

        # only clone voice once per speaker
        if speaker not in voice_cache:
            print(f"     Cloning voice for {speaker}...")

            # extract speaker's voice sample using timestamps
            speaker_audio = extract_segment(
                clean_audio,
                segment["start_time"],
                segment["end_time"],
                speaker
            )

            # send to ElevenLabs → get voice_id (voiceprint)
            voice_id = create_voice_clone(
                elevenlabs_api_key,
                speaker_audio,
                speaker
            )

            voice_cache[speaker] = voice_id
        else:
            voice_id = voice_cache[speaker]
            print(f"     Using cached voice for {speaker}")

        # generate dubbed speech:
        # voiceprint (voice_id) + text → spectrogram → numbers → audio
        audio_bytes = generate_speech(
            elevenlabs_api_key,
            voice_id,
            segment["translated_text"]
        )

        # save dubbed segment
        output_path = f"output/dubbed_{i}_{speaker}.mp3"
        with open(output_path, "wb") as f:
            f.write(audio_bytes)

        dubbed_segments.append({
            "speaker":    speaker,
            "start_time": segment["start_time"],
            "end_time":   segment["end_time"],
            "audio_path": output_path
        })

        print(f"     Saved: {output_path}")

    print(f"[Voice Cloning] Generated {len(dubbed_segments)} dubbed segments")
    return dubbed_segments
