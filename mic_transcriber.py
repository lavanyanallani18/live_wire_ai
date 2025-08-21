# mic_train.py  — microphone recorder (sounddevice + soundfile)

import sounddevice as sd
import soundfile as sf
import numpy as np
import argparse

def record_sound(filename: str = "output.wav", duration: float = 5.0, samplerate: int = 44100, channels: int = 1):
    """
    Capture audio from the default microphone and save it as a WAV file.

    Args:
        filename: Output WAV path.
        duration: Seconds to record.
        samplerate: Samples per second (e.g., 44100).
        channels: Number of channels (1 = mono, 2 = stereo).
    """
    print(f"▶️ Recording {duration}s at {samplerate} Hz ({channels} ch) …")
    # Allocate an array and record in one shot
    frames = int(duration * samplerate)
    audio = sd.rec(frames, samplerate=samplerate, channels=channels, dtype="int16")
    sd.wait()

    # Optionally normalize extremely quiet captures (keeps int16 range)
    if np.max(np.abs(audio)) == 0:
        print("ℹ️ Silence detected; saving raw capture.")
    sf.write(filename, audio, samplerate)
    print(f"✅ Saved: {filename}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Record microphone audio to a WAV file.")
    parser.add_argument("-o", "--output", default="output.wav", help="Output WAV filename (default: output.wav)")
    parser.add_argument("-d", "--duration", type=float, default=5.0, help="Recording duration in seconds (default: 5.0)")
    parser.add_argument("-r", "--samplerate", type=int, default=44100, help="Sample rate (default: 44100)")
    parser.add_argument("-c", "--channels", type=int, default=1, help="Number of channels (1=mono, 2=stereo; default: 1)")
    args = parser.parse_args()

    record_sound(
        filename=args.output,
        duration=args.duration,
        samplerate=args.samplerate,
        channels=args.channels,
    )
