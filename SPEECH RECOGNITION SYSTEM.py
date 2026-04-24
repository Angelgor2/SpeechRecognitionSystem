import speech_recognition as sr

def transcribe_audio_basic(audio_file_path):
    # Initialize the recognizer
    recognizer = sr.Recognizer()

    # Load the audio file
    with sr.AudioFile(audio_file_path) as source:
        print("Listening to the audio file...")
        # Record the audio data from the file
        audio_data = recognizer.record(source)

    try:
        # Use Google's free Web Speech API to transcribe
        print("Transcribing...")
        text = recognizer.recognize_google(audio_data)
        print("\n--- Transcription ---")
        print(text)
        
    except sr.UnknownValueError:
        print("Error: The audio was unclear and could not be understood.")
    except sr.RequestError as e:
        print(f"Error: Could not request results from the service; {e}")

# --- MAIN EXECUTION ---
# Since the audio file 'my_audio_clip.wav' is in the exact same folder 
# as this Python script, we just use the file name directly.
audio_path = "my_audio_clip.wav"

# Run the function
transcribe_audio_basic(audio_path)