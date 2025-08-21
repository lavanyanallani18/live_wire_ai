import warnings
warnings.filterwarnings("ignore")

import whisper

# Initialize the Whisper model
asr_model = whisper.load_model("base")

# Run transcription on the saved audio file
transcription = asr_model.transcribe("output.wav")

# Display the output
print("Transcribed Text:")
print(transcription["text"])
