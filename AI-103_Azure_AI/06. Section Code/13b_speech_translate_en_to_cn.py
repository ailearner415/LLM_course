
import os
from dotenv import load_dotenv
import azure.cognitiveservices.speech as speechsdk

load_dotenv()

speech_key = os.getenv("MS_FOUNDRY_API_KEY")
speech_region = "eastus2"

if not speech_key:
    raise ValueError("MS_FOUNDRY_API_KEY is missing.")


# ---------------------------------------------------------
# Translation configuration
# ---------------------------------------------------------

translation_config = speechsdk.translation.SpeechTranslationConfig(
    subscription=speech_key,
    region=speech_region
)

# The language spoken into the microphone.
source_language = "en-US"

# Select one target language.
target_language = "yue"        # Cantonese
# target_language = "zh-Hans"  # Simplified Chinese
# target_language = "zh-Hant"  # Traditional Chinese

translation_config.speech_recognition_language = source_language
translation_config.add_target_language(target_language)


# ---------------------------------------------------------
# Microphone configuration
# ---------------------------------------------------------

audio_config = speechsdk.audio.AudioConfig(
    use_default_microphone=True
)

translation_recognizer = speechsdk.translation.TranslationRecognizer(
    translation_config=translation_config,
    audio_config=audio_config
)


# ---------------------------------------------------------
# Event handlers
# ---------------------------------------------------------

def recognizing_handler(evt):
    """Display partial recognition while the user is speaking."""

    if evt.result.text:
        print(
            f"\rRecognizing: {evt.result.text}",
            end="",
            flush=True
        )


def recognized_handler(evt):
    """Display the final source text and translated text."""

    result = evt.result

    if result.reason == speechsdk.ResultReason.TranslatedSpeech:
        translated_text = result.translations.get(target_language)

        print("\n")
        print(f"Original ({source_language}):")
        print(result.text)

        print(f"\nTranslation ({target_language}):")

        if translated_text:
            print(translated_text)
        else:
            print("No translation was returned.")

        print("\nListening... Press Enter to stop.")

    elif result.reason == speechsdk.ResultReason.RecognizedSpeech:
        print("\nSpeech was recognized, but no translation was returned.")
        print(result.text)

    elif result.reason == speechsdk.ResultReason.NoMatch:
        print("\nNo recognizable speech was detected.")


def canceled_handler(evt):
    """Display cancellation and error details."""

    print("\nRecognition canceled.")
    print(f"Reason: {evt.reason}")

    if evt.reason == speechsdk.CancellationReason.Error:
        print(f"Error code: {evt.error_code}")
        print(f"Error details: {evt.error_details}")


def session_started_handler(evt):
    print("\nTranslation session started.")


def session_stopped_handler(evt):
    print("\nTranslation session stopped.")


# ---------------------------------------------------------
# Connect the event handlers
# ---------------------------------------------------------

translation_recognizer.recognizing.connect(recognizing_handler)
translation_recognizer.recognized.connect(recognized_handler)
translation_recognizer.canceled.connect(canceled_handler)
translation_recognizer.session_started.connect(
    session_started_handler
)
translation_recognizer.session_stopped.connect(
    session_stopped_handler
)


# ---------------------------------------------------------
# Start continuous translation
# ---------------------------------------------------------

print("Continuous speech translation started.")
print(f"Source language: {source_language}")
print(f"Target language: {target_language}")
print("Speak into the microphone.")
print("Press Enter to stop.\n")

translation_recognizer.start_continuous_recognition_async().get()

try:
    input()
except KeyboardInterrupt:
    pass
finally:
    translation_recognizer.stop_continuous_recognition_async().get()

print("Translation ended.")
