import sounddevice as sd
import soundfile as sf
import threading
import os
import ffmpeg
import numpy as np
import sys
import wave

# === SETTINGS ===
MIC_DEVICE = 0            # Microphone index
SYS_DEVICE = 1            # System audio index (e.g., VB Cable)
SAMPLE_RATE = 48000
CHANNELS = 1
DTYPE = "int16"

MIC_FILE = "mic.wav"
SYS_FILE = "system.wav"
OUTPUT_FILE = "combined.wav"

def capture_stream(filename, device, tag):
    """Record audio from a given input device and save to a WAV file."""
    def audio_callback(indata, frames, time, status):
        if status:
            print(f"[{tag} WARNING] {status}", file=sys.stderr)
        file.write(indata)
        peak = np.abs(indata).max()
        bar = "#" * int(peak / 1000)
        print(f"[{tag}] {bar}", end="\r")

    with sf.SoundFile(filename, mode="w", samplerate=SAMPLE_RATE,
                      channels=CHANNELS, subtype="PCM_16") as file:
        with sd.InputStream(device=device, samplerate=SAMPLE_RATE,
                            channels=CHANNELS, dtype=DTYPE,
                            callback=audio_callback):
            print(f"[{tag}] Recording from device {device} → {filename}")
            input(f"[{tag}] Press ENTER to finish.\n")
            print(f"[{tag}] Saved {filename}")

def audio_length(path):
    """Get the duration of a WAV file in seconds."""
    with wave.open(path, "rb") as wf:
        return wf.getnframes() / float(wf.getframerate())

def merge_audio_files(mic_path, sys_path, output_path):
    """Merge microphone + system audio into a stereo WAV file."""
    print("[INFO] Combining audio files...")

    # Export to separate channels
    ffmpeg.input(mic_path).output("left.wav").run(overwrite_output=True, quiet=True)
    ffmpeg.input(sys_path).output("right.wav").run(overwrite_output=True, quiet=True)

    # Trim to shortest duration
    min_duration = min(audio_length("left.wav"), audio_length("right.wav"))
    ffmpeg.input("left.wav").output("left_trimmed.wav", t=min_duration).run(overwrite_output=True, quiet=True)
    ffmpeg.input("right.wav").output("right_trimmed.wav", t=min_duration).run(overwrite_output=True, quiet=True)

    # Merge into stereo
    (
        ffmpeg
        .filter([ffmpeg.input("left_trimmed.wav"), ffmpeg.input("right_trimmed.wav")],
                "amerge", inputs=2)
        .output(output_path, ac=2, format="wav")
        .run(overwrite_output=True, quiet=True)
    )

    # Clean temp files
    for temp in ["left.wav", "right.wav", "left_trimmed.wav", "right_trimmed.wav"]:
        if os.path.exists(temp):
            os.remove(temp)

    print(f"[INFO] Final merged file: {output_path}")

if __name__ == "__main__":
    print("[INFO] Starting dual recording... Press ENTER in one window to stop both.")

    mic_thread = threading.Thread(target=capture_stream, args=(MIC_FILE, MIC_DEVICE, "MIC"))
    sys_thread = threading.Thread(target=capture_stream, args=(SYS_FILE, SYS_DEVICE, "SYSTEM"))

    mic_thread.start()
    sys_thread.start()

    mic_thread.join()
    sys_thread.join()

    merge_audio_files(MIC_FILE, SYS_FILE, OUTPUT_FILE)
