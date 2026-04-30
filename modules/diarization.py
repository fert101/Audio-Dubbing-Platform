from pyannote.audio import Pipeline

def diarize_audio(input_file, hf_token):
    print(f"[Diarization] Identifying speakers in: {input_file}")

    pipeline = Pipeline.from_pretrained(
        "pyannote/speaker-diarization-3.1",
        use_auth_token=hf_token
    )

    diarization = pipeline(input_file)

    segments = []
    for turn, _, speaker in diarization.itertracks(yield_label=True):
        segments.append({
            "speaker": speaker,
            "start_time": round(turn.start, 2),
            "end_time": round(turn.end, 2)
        })
        print(f"  → {speaker}: {round(turn.start, 2)}s to {round(turn.end, 2)}s")

    print(f"[Diarization] Found {len(set(s['speaker'] for s in segments))} speakers, {len(segments)} segments")
    return segments
