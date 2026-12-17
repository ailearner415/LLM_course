import os
import threading
import tkinter as tk
from tkinter import ttk

from dotenv import load_dotenv
import azure.cognitiveservices.speech as speechsdk


# =========================================================
# Load Azure Speech configuration
# =========================================================

load_dotenv()

speech_key = os.getenv("MS_FOUNDRY_API_KEY")
#speech_region = os.getenv("MS_SPEECH_REGION", "eastus2")
speech_region = "eastus2"

if not speech_key:
    raise ValueError(
        "MS_FOUNDRY_API_KEY was not found in the "
        ".env file or environment variables."
    )


# =========================================================
# Translation directions
# =========================================================

TRANSLATION_DIRECTIONS = {
    "english_to_cantonese": {
        # Locale used to recognize speech from the microphone.
        "source_locale": "en-US",
        "source_name": "English",

        # Language code used for the translated text.
        "target_language": "yue",
        "target_name": "Cantonese",

        # Voice used to speak the translated result.
        "voice_name": "zh-HK-HiuMaanNeural",
    },

    "cantonese_to_english": {
        # Correct Azure Speech recognition locale for
        # Hong Kong Cantonese.
        "source_locale": "zh-HK",
        "source_name": "Cantonese",

        # Language code used for the translated text.
        "target_language": "en",
        "target_name": "English",

        # Voice used to speak the translated result.
        "voice_name": "en-US-JennyNeural",
    },
}


# =========================================================
# Shared application state
# =========================================================

state_lock = threading.Lock()

is_listening = False
stop_requested = None
active_button = None


# =========================================================
# GUI helper functions
# =========================================================

def update_status(message):
    """Update the multiline status box safely."""

    def update():
        print(message)

        status_text_box.config(state="normal")
        status_text_box.delete("1.0", tk.END)
        status_text_box.insert(tk.END, message)
        status_text_box.config(state="disabled")

    window.after(0, update)


def update_partial_text(text):
    """Display partial speech recognition while listening."""

    window.after(
        0,
        lambda: partial_variable.set(text)
    )


def update_results(
    source_name,
    original_text,
    target_name,
    translated_text
):
    """Display original and translated text."""

    def update():
        original_label.config(
            text=f"Original ({source_name})"
        )

        translation_label.config(
            text=f"Translation ({target_name})"
        )

        original_text_box.config(state="normal")
        original_text_box.delete("1.0", tk.END)
        original_text_box.insert(
            tk.END,
            original_text
        )
        original_text_box.config(state="disabled")

        translation_text_box.config(state="normal")
        translation_text_box.delete("1.0", tk.END)
        translation_text_box.insert(
            tk.END,
            translated_text
        )
        translation_text_box.config(state="disabled")

    window.after(0, update)


def clear_results():
    """Clear results at the beginning of a new turn."""

    def clear():
        partial_variable.set("")

        original_text_box.config(state="normal")
        original_text_box.delete("1.0", tk.END)
        original_text_box.config(state="disabled")

        translation_text_box.config(state="normal")
        translation_text_box.delete("1.0", tk.END)
        translation_text_box.config(state="disabled")

    window.after(0, clear)


def set_button_states(listening_button=None):
    """
    Manage button availability.

    When one button is being held, the other button is disabled.
    The active button remains enabled so that it can receive the
    mouse-release event.
    """

    def update():
        if listening_button is None:
            english_to_cantonese_button.config(
                state="normal"
            )

            cantonese_to_english_button.config(
                state="normal"
            )

            return

        if listening_button == english_to_cantonese_button:
            english_to_cantonese_button.config(
                state="normal"
            )

            cantonese_to_english_button.config(
                state="disabled"
            )

        elif listening_button == cantonese_to_english_button:
            english_to_cantonese_button.config(
                state="disabled"
            )

            cantonese_to_english_button.config(
                state="normal"
            )

    window.after(0, update)


# =========================================================
# Text-to-speech
# =========================================================

def speak_text(text, voice_name):
    """
    Speak translated text through the Windows default speaker.

    The audio is played and then discarded. It is not saved.
    """

    synthesis_config = speechsdk.SpeechConfig(
        subscription=speech_key,
        region=speech_region
    )

    synthesis_config.speech_synthesis_voice_name = (
        voice_name
    )

    speaker_config = speechsdk.audio.AudioOutputConfig(
        use_default_speaker=True
    )

    synthesizer = speechsdk.SpeechSynthesizer(
        speech_config=synthesis_config,
        audio_config=speaker_config
    )

    synthesis_result = (
        synthesizer
        .speak_text_async(text)
        .get()
    )

    if (
        synthesis_result.reason
        == speechsdk.ResultReason.SynthesizingAudioCompleted
    ):
        return

    if (
        synthesis_result.reason
        == speechsdk.ResultReason.Canceled
    ):
        cancellation = (
            speechsdk.SpeechSynthesisCancellationDetails
            .from_result(synthesis_result)
        )

        message = (
            "Speech synthesis was canceled.\n"
            f"Reason: {cancellation.reason}"
        )

        if cancellation.error_details:
            message += (
                "\nError details: "
                f"{cancellation.error_details}"
            )

        raise RuntimeError(message)

    raise RuntimeError(
        "Speech synthesis returned an unexpected result: "
        f"{synthesis_result.reason}"
    )


# =========================================================
# Continuous recognition while button is held
# =========================================================

def recognition_worker(direction_name, stop_event):
    """
    Listen continuously until the user releases the button.

    Azure can finalize multiple utterances when pauses occur.
    This function collects all finalized original and translated
    segments until the button is released.
    """

    global is_listening
    global active_button
    global stop_requested

    direction = TRANSLATION_DIRECTIONS[direction_name]

    source_locale = direction["source_locale"]
    source_name = direction["source_name"]
    target_language = direction["target_language"]
    target_name = direction["target_name"]
    voice_name = direction["voice_name"]

    original_parts = []
    translated_parts = []

    cancellation_message = []
    session_stopped_event = threading.Event()

    try:
        # -------------------------------------------------
        # Configure Speech Translation
        # -------------------------------------------------

        translation_config = (
            speechsdk.translation.SpeechTranslationConfig(
                subscription=speech_key,
                region=speech_region
            )
        )

        translation_config.speech_recognition_language = (
            source_locale
        )

        translation_config.add_target_language(
            target_language
        )

        microphone_config = speechsdk.audio.AudioConfig(
            use_default_microphone=True
        )

        recognizer = (
            speechsdk.translation.TranslationRecognizer(
                translation_config=translation_config,
                audio_config=microphone_config
            )
        )

        # -------------------------------------------------
        # Recognition callbacks
        # -------------------------------------------------

        def recognizing_handler(evt):
            """Handle partial recognition results."""

            if evt.result.text:
                update_partial_text(
                    f"Hearing: {evt.result.text}"
                )

        def recognized_handler(evt):
            """Handle finalized recognition results."""

            result = evt.result

            if (
                result.reason
                == speechsdk.ResultReason.TranslatedSpeech
            ):
                translated_text = result.translations.get(
                    target_language
                )

                if result.text:
                    original_parts.append(
                        result.text.strip()
                    )

                if translated_text:
                    translated_parts.append(
                        translated_text.strip()
                    )

                current_original = " ".join(
                    original_parts
                ).strip()

                current_translation = " ".join(
                    translated_parts
                ).strip()

                update_results(
                    source_name=source_name,
                    original_text=current_original,
                    target_name=target_name,
                    translated_text=current_translation
                )

                update_partial_text("")

                update_status(
                    f"Listening for {source_name}.\n"
                    "Continue holding the button, or release "
                    "the button to finish."
                )

            elif (
                result.reason
                == speechsdk.ResultReason.NoMatch
            ):
                update_partial_text(
                    "No recognizable speech in this segment."
                )

        def canceled_handler(evt):
            """Display detailed cancellation information."""

            message = (
                "Recognition canceled.\n"
                f"Reason: {evt.reason}"
            )

            error_code = getattr(
                evt,
                "error_code",
                None
            )

            error_details = getattr(
                evt,
                "error_details",
                None
            )

            if error_code is not None:
                message += f"\nError code: {error_code}"

            if error_details:
                message += (
                    f"\nError details: {error_details}"
                )

            print(message)

            cancellation_message.append(message)
            session_stopped_event.set()
            stop_event.set()

        def session_started_handler(evt):
            print(
                f"Recognition session started for "
                f"{source_name}."
            )

        def session_stopped_handler(evt):
            print(
                f"Recognition session stopped for "
                f"{source_name}."
            )

            session_stopped_event.set()

        # -------------------------------------------------
        # Connect callbacks
        # -------------------------------------------------

        recognizer.recognizing.connect(
            recognizing_handler
        )

        recognizer.recognized.connect(
            recognized_handler
        )

        recognizer.canceled.connect(
            canceled_handler
        )

        recognizer.session_started.connect(
            session_started_handler
        )

        recognizer.session_stopped.connect(
            session_stopped_handler
        )

        # -------------------------------------------------
        # Start continuous recognition
        # -------------------------------------------------

        update_status(
            f"Listening for {source_name}.\n"
            "Keep holding the button while speaking."
        )

        recognizer.start_continuous_recognition_async().get()

        # Wait until the button-release handler signals this
        # event, or recognition is canceled.
        stop_event.wait()

        update_partial_text("")

        if cancellation_message:
            update_status(cancellation_message[0])
            return

        update_status(
            "Stopping the microphone and completing "
            "the translation..."
        )

        recognizer.stop_continuous_recognition_async().get()

        # Give the SDK a short opportunity to deliver the last
        # finalized result after recognition stops.
        session_stopped_event.wait(timeout=3)

        if cancellation_message:
            update_status(cancellation_message[0])
            return

        # -------------------------------------------------
        # Combine all finalized segments
        # -------------------------------------------------

        original_text = " ".join(
            original_parts
        ).strip()

        translated_text = " ".join(
            translated_parts
        ).strip()

        if not original_text:
            update_status(
                "No recognizable speech was detected.\n"
                "Hold the button, speak clearly, and release "
                "the button after finishing."
            )

            return

        if not translated_text:
            update_status(
                "Speech was recognized, but Azure did not "
                "return a translation."
            )

            return

        update_results(
            source_name=source_name,
            original_text=original_text,
            target_name=target_name,
            translated_text=translated_text
        )

        # Recognition is already stopped, so microphone input
        # will not capture the synthesized output.
        update_status(
            f"Speaking the {target_name} translation..."
        )

        speak_text(
            text=translated_text,
            voice_name=voice_name
        )

        update_status(
            "Ready.\n"
            "Press and hold either translation button."
        )

    except Exception as exception:
        update_status(
            "Application error:\n"
            f"{type(exception).__name__}: {exception}"
        )

    finally:
        with state_lock:
            is_listening = False
            active_button = None
            stop_requested = None

        set_button_states()


# =========================================================
# Mouse press and release handlers
# =========================================================

def button_pressed(event, direction_name):
    """
    Start recognition when the left mouse button is pressed.
    """

    global is_listening
    global stop_requested
    global active_button

    selected_button = event.widget

    with state_lock:
        if is_listening:
            return "break"

        is_listening = True
        stop_requested = threading.Event()
        active_button = selected_button

        current_stop_event = stop_requested

    clear_results()
    set_button_states(selected_button)

    worker = threading.Thread(
        target=recognition_worker,
        args=(
            direction_name,
            current_stop_event
        ),
        daemon=True
    )

    worker.start()

    return "break"


def button_released(event):
    """
    Stop recognition when the left mouse button is released.
    """

    global stop_requested

    with state_lock:
        current_stop_event = stop_requested

    if current_stop_event is not None:
        update_status(
            "Button released.\n"
            "Finishing the current translation..."
        )

        current_stop_event.set()

    return "break"


# =========================================================
# Handle application closing
# =========================================================

def close_application():
    """
    Stop recognition before closing the window.
    """

    global stop_requested

    with state_lock:
        current_stop_event = stop_requested

    if current_stop_event is not None:
        current_stop_event.set()

    window.destroy()


# =========================================================
# Create Tkinter interface
# =========================================================

window = tk.Tk()

window.title(
    "English and Cantonese Translator"
)

window.geometry("720x630")
window.minsize(620, 550)

window.protocol(
    "WM_DELETE_WINDOW",
    close_application
)

main_frame = ttk.Frame(
    window,
    padding=18
)

main_frame.pack(
    fill="both",
    expand=True
)


# ---------------------------------------------------------
# Title and instructions
# ---------------------------------------------------------

title_label = ttk.Label(
    main_frame,
    text="English and Cantonese Voice Translator",
    font=("Segoe UI", 18, "bold")
)

title_label.pack(
    pady=(0, 10)
)

instruction_label = ttk.Label(
    main_frame,
    text=(
        "Press and hold a direction button while speaking. "
        "Release the button when you finish. The application "
        "will display and speak the translation."
    ),
    wraplength=660,
    justify="center"
)

instruction_label.pack(
    pady=(0, 20)
)


# ---------------------------------------------------------
# Translation direction buttons
# ---------------------------------------------------------

button_frame = ttk.Frame(main_frame)

button_frame.pack(
    fill="x",
    pady=(0, 18)
)

button_frame.columnconfigure(
    0,
    weight=1
)

button_frame.columnconfigure(
    1,
    weight=1
)

english_to_cantonese_button = ttk.Button(
    button_frame,
    text="Hold: English → Cantonese"
)

english_to_cantonese_button.grid(
    row=0,
    column=0,
    padx=(0, 8),
    ipadx=10,
    ipady=14,
    sticky="ew"
)

english_to_cantonese_button.bind(
    "<ButtonPress-1>",
    lambda event: button_pressed(
        event,
        "english_to_cantonese"
    )
)

english_to_cantonese_button.bind(
    "<ButtonRelease-1>",
    button_released
)

cantonese_to_english_button = ttk.Button(
    button_frame,
    text="Hold: Cantonese → English"
)

cantonese_to_english_button.grid(
    row=0,
    column=1,
    padx=(8, 0),
    ipadx=10,
    ipady=14,
    sticky="ew"
)

cantonese_to_english_button.bind(
    "<ButtonPress-1>",
    lambda event: button_pressed(
        event,
        "cantonese_to_english"
    )
)

cantonese_to_english_button.bind(
    "<ButtonRelease-1>",
    button_released
)


# ---------------------------------------------------------
# Partial recognition text
# ---------------------------------------------------------

partial_variable = tk.StringVar(value="")

partial_label = ttk.Label(
    main_frame,
    textvariable=partial_variable,
    foreground="#666666",
    wraplength=660
)

partial_label.pack(
    fill="x",
    pady=(0, 10)
)


# ---------------------------------------------------------
# Original speech text
# ---------------------------------------------------------

original_label = ttk.Label(
    main_frame,
    text="Original",
    font=("Segoe UI", 11, "bold")
)

original_label.pack(
    anchor="w"
)

original_text_box = tk.Text(
    main_frame,
    height=6,
    wrap="word",
    font=("Microsoft JhengHei UI", 12),
    state="disabled"
)

original_text_box.pack(
    fill="both",
    expand=True,
    pady=(5, 15)
)


# ---------------------------------------------------------
# Translated text
# ---------------------------------------------------------

translation_label = ttk.Label(
    main_frame,
    text="Translation",
    font=("Segoe UI", 11, "bold")
)

translation_label.pack(
    anchor="w"
)

translation_text_box = tk.Text(
    main_frame,
    height=6,
    wrap="word",
    font=("Microsoft JhengHei UI", 12),
    state="disabled"
)

translation_text_box.pack(
    fill="both",
    expand=True,
    pady=(5, 15)
)


# ---------------------------------------------------------
# Status and error details
# ---------------------------------------------------------

status_title = ttk.Label(
    main_frame,
    text="Status",
    font=("Segoe UI", 10, "bold")
)

status_title.pack(
    anchor="w"
)

status_text_box = tk.Text(
    main_frame,
    height=4,
    wrap="word",
    font=("Segoe UI", 9),
    foreground="#005a9e",
    relief="solid",
    borderwidth=1
)

status_text_box.pack(
    fill="x",
    pady=(5, 0)
)

status_text_box.insert(
    tk.END,
    "Ready.\nPress and hold either translation button."
)

status_text_box.config(
    state="disabled"
)


# =========================================================
# Start the GUI
# =========================================================

window.mainloop()