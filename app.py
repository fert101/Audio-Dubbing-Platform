"""
Streamlit UI for AI Audio Dubbing Platform
Run with: streamlit run app.py
"""

import streamlit as st
import os
import tempfile
from main import run_pipeline

st.set_page_config(
    page_title="AI Audio Dubbing Platform",
    page_icon="🎙️",
    layout="centered"
)

st.title("🎙️ AI Audio Dubbing Platform")
st.markdown("Upload a video or audio file and get it dubbed in any language!")

# ── Sidebar Config ────────────────────────────────
st.sidebar.header("⚙️ Configuration")

hf_token = st.sidebar.text_input(
    "HuggingFace Token",
    type="password",
    help="Get from huggingface.co/settings/tokens"
)

elevenlabs_key = st.sidebar.text_input(
    "ElevenLabs API Key",
    type="password",
    help="Get from elevenlabs.io"
)

whisper_model = st.sidebar.selectbox(
    "Whisper Model Size",
    ["tiny", "base", "small", "medium", "large"],
    index=1,
    help="Larger = more accurate but slower"
)

# ── Language Selection ────────────────────────────
LANGUAGES = {
    "Hindi":      "hi",
    "French":     "fr",
    "Spanish":    "es",
    "German":     "de",
    "Japanese":   "ja",
    "Arabic":     "ar",
    "Portuguese": "pt",
    "Italian":    "it",
    "Korean":     "ko",
    "Chinese":    "zh-CN",
}

target_lang_name = st.selectbox(
    "🌐 Target Language",
    list(LANGUAGES.keys())
)
target_lang_code = LANGUAGES[target_lang_name]

# ── File Upload ───────────────────────────────────
uploaded_file = st.file_uploader(
    "📁 Upload Video or Audio File",
    type=["mp4", "mp3", "wav", "avi", "mov"]
)

# ── Run Pipeline ──────────────────────────────────
if uploaded_file and st.button("🚀 Start Dubbing"):

    if not hf_token or not elevenlabs_key:
        st.error("Please enter your API keys in the sidebar!")
    else:
        # save uploaded file temporarily
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=os.path.splitext(uploaded_file.name)[1]
        ) as tmp:
            tmp.write(uploaded_file.read())
            input_path = tmp.name

        # run full pipeline
        with st.spinner("Processing... this may take a few minutes"):

            config = {
                "input_file":         input_path,
                "target_language":    target_lang_code,
                "hf_token":           hf_token,
                "elevenlabs_api_key": elevenlabs_key,
                "whisper_model":      whisper_model,
            }

            try:
                output_file = run_pipeline(config)

                st.success("✅ Dubbing Complete!")

                # play output audio
                st.audio(output_file)

                # download button
                with open(output_file, "rb") as f:
                    st.download_button(
                        label="⬇️ Download Dubbed Audio",
                        data=f,
                        file_name="dubbed_output.wav",
                        mime="audio/wav"
                    )

            except Exception as e:
                st.error(f"Error: {str(e)}")

# ── Pipeline Diagram ──────────────────────────────
st.markdown("---")
st.markdown("### 🔄 Pipeline")
st.code("""
Audio/Video Input
      ↓
Audio Extraction    → extracts audio track from video
      ↓
Noise Suppression   → removes background noise
      ↓
Speaker Diarization → identifies who spoke when
      ↓
ASR (Whisper)       → converts speech to text
      ↓
Translation         → translates to target language
      ↓
Voice Cloning       → regenerates speech in same voice
      ↓
Audio Alignment     → syncs dubbed audio with timestamps
      ↓
Dubbed Output ✅
""")
