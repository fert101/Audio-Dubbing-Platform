import soundfile as sf
import numpy as np
from pydub import AudioSegment
import librosa

def load_audio_segment(audio_path):
    """Helper: loads dubbed audio segment"""
    return AudioSegment.from_file(audio_path)

def stretch_audio(audio_path, target_duration_sec):
    """
    Stretches or compresses dubbed audio to fit original timestamp.
    Too long  → compress it
    Too short → stretch it
    """
    audio, rate     = librosa.load(audio_path, sr=None)
    current_dur     = librosa.get_duration(y=audio, sr=rate)
    stretch_factor  = current_dur / target_duration_sec

    # stretch/compress using librosa time stretching
    stretched = librosa.effects.time_stretch(audio, rate=stretch_factor)

    stretched_path = audio_path.replace(".mp3", "_aligned.wav")
    sf.write(stretched_path, stretched, rate)
    return stretched_path

def align_audio(dubbed_segments, original_audio, output_file="output/dubbed_output.wav"):
    """
    Step 7 - Audio Alignment and Synchronization
    Places each dubbed segment at exact original timestamp.
    Stretches/compresses dubbed audio to match original duration.
    Uses timestamps from diarization as the backbone.
    """
    print(f"[Alignment] Aligning {len(dubbed_segments)} segments")

    # load original audio to get total duration
    original, rate  = sf.read(original_audio)
    total_duration  = len(original) / rate
    total_samples   = len(original)

    # create empty output array (silence)
    output = np.zeros(total_samples)

    for segment in dubbed_segments:
        speaker    = segment["speaker"]
        start_time = segment["start_time"]
        end_time   = segment["end_time"]
        audio_path = segment["audio_path"]

        print(f"  → Aligning {speaker}: {start_time}s to {end_time}s")

        # original duration for this segment (from diarization timestamps)
        original_duration = end_time - start_time

        # stretch/compress dubbed audio to fit original duration
        aligned_path = stretch_audio(audio_path, original_duration)

        # load aligned audio
        aligned_audio, aligned_rate = sf.read(aligned_path)

        # convert start time to sample index
        start_idx = int(start_time * rate)
        end_idx   = start_idx + len(aligned_audio)

        # make sure we don't go out of bounds
        if end_idx > total_samples:
            aligned_audio = aligned_audio[:total_samples - start_idx]
            end_idx       = total_samples

        # place dubbed audio at exact original timestamp
        output[start_idx:end_idx] += aligned_audio

        print(f"     Placed at {start_time}s → {end_time}s")

    # save final dubbed output
    sf.write(output_file, output, rate)
    print(f"[Alignment] Final dubbed output saved: {output_file}")
    return output_file
