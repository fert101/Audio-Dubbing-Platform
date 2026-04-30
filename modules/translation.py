from deep_translator import GoogleTranslator

def translate_text(transcriptions, target_language="hi"):
    """
    Step 5 - Translation Engine
    Translates transcribed text into target language.
    Auto detects source language.
    Preserves speaker info and timestamps.
    """
    print(f"[Translation] Translating to language code: '{target_language}'")

    # create google translator
    # source="auto" → auto detects input language
    # so works for ANY source language!
    translator = GoogleTranslator(
        source="auto",
        target=target_language
    )

    translations = []

    for segment in transcriptions:
        print(f"  → Translating: '{segment['text']}'")

        translated = translator.translate(segment["text"])

        translations.append({
            "speaker":          segment["speaker"],
            "start_time":       segment["start_time"],
            "end_time":         segment["end_time"],
            "original_text":    segment["text"],       # keep original for debugging
            "translated_text":  translated             # translated output
        })

        print(f"     Result: '{translated}'")

    print(f"[Translation] Translated {len(translations)} segments")
    return translations
