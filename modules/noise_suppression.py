import noisereduce as nr
import soundfile as sf

def suppress_noise(input_file, output_file="output/clean_audio.wav"):
    
    """ Speech to numbers and remove noise numbers and convert clean numbers back to audio at 16kHz """
    print(f"[Noise Suppression] Processing: {input_file}")

    # read audio file → convert to numbers
    audio, rate = sf.read(input_file)

    # remove noise patterns from numbers
    clean = nr.reduce_noise(y=audio, sr=rate)

    # convert clean numbers back to audio file
    sf.write(output_file, clean, rate)

    print(f"[Noise Suppression] Clean audio saved to: {output_file}")
    return output_file
