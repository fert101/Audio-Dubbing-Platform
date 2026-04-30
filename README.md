# 🎙️ AI Audio Dubbing Platform

An end-to-end AI-powered audio dubbing platform built for the T4 Hackathon.

## Pipeline

```
Audio/Video Input → Audio Extraction → Noise Suppression → Speaker Diarization
→ ASR → Translation → Voice Cloning/TTS → Audio Alignment → Dubbed Output
```

## Project Structure

```
audio_dubbing_platform/
│
├── main.py                        # main pipeline runner
├── app.py                         # streamlit web UI
├── requirements.txt               # dependencies
│
├── modules/
│   ├── audio_extraction.py        # Step 1 - extract audio from video
│   ├── noise_suppression.py       # Step 2 - remove background noise
│   ├── diarization.py             # Step 3 - identify speakers
│   ├── asr.py                     # Step 4 - speech to text (Whisper)
│   ├── translation.py             # Step 5 - translate text
│   ├── voice_cloning.py           # Step 6 - clone voice + generate speech
│   └── alignment.py               # Step 7 - sync dubbed audio
│
├── input/                         # place your input files here
└── output/                        # dubbed output saved here
```

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Install FFmpeg

```bash
# Mac
brew install ffmpeg

# Ubuntu/Linux
sudo apt install ffmpeg

# Windows
# Download from https://ffmpeg.org/download.html
```

### 3. Get API Keys

- **HuggingFace Token** → https://huggingface.co/settings/tokens
- **ElevenLabs API Key** → https://elevenlabs.io

### 4. Configure

Edit `main.py` and fill in your keys:

```python
CONFIG = {
    "input_file":         "input/video.mp4",
    "target_language":    "hi",               # hi=hindi, fr=french, es=spanish
    "hf_token":           "YOUR_HUGGINGFACE_TOKEN",
    "elevenlabs_api_key": "YOUR_ELEVENLABS_API_KEY",
    "whisper_model":      "base",
}
```

## Running

### Option 1 - Terminal

```bash
python main.py
```

### Option 2 - Streamlit UI

```bash
streamlit run app.py
```

## Language Codes

| Language   | Code  |
|------------|-------|
| Hindi      | hi    |
| French     | fr    |
| Spanish    | es    |
| German     | de    |
| Japanese   | ja    |
| Arabic     | ar    |
| Portuguese | pt    |
| Italian    | it    |
| Korean     | ko    |
| Chinese    | zh-CN |

## Tools Used

| Step                | Tool            |
|---------------------|-----------------|
| Audio Extraction    | FFmpeg          |
| Noise Suppression   | noisereduce     |
| Speaker Diarization | PyAnnote        |
| ASR                 | OpenAI Whisper  |
| Translation         | Google Translate|
| Voice Cloning / TTS | ElevenLabs      |
| Audio Alignment     | librosa + pydub |
