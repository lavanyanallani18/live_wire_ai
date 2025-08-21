# 🎙️ Dual Audio Transcriber

This tool captures audio from both the microphone and the system at the same time, merges them into a stereo track, and saves the recordings locally.

## ✨ Key Capabilities

* Simultaneously record mic input and system audio
* Save separate files (`mic.wav`, `system.wav`) plus a merged stereo file (`merged.wav`)
* End recording easily by pressing `ENTER`

## 🚀 Getting Started

1. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

2. Run the script:

   ```bash
   python record_both.py
   ```

3. Choose:

   * Your microphone device
   * System output device (e.g., VB Cable)

4. Stop recording by hitting `ENTER`.

## 📂 Generated Files

* **`mic.wav`** – raw microphone capture
* **`system.wav`** – raw system audio capture
* **`merged.wav`** – final merged stereo output

## 📦 Requirements

* `sounddevice`
* `numpy`
* `ffmpeg-python`
* [FFmpeg](https://ffmpeg.org/download.html) installed and accessible in your system PATH

