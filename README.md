# Eye-Based Mental Fatigue Detection

An early Python prototype exploring a desktop interface for fatigue-related monitoring, with webcam display and an experimental voice-analysis module.

> **Implementation status:** This repository is an incomplete prototype. Eye-based fatigue detection is currently a placeholder and is **not implemented**. The voice module uses simple pitch and audio-energy thresholds; it is not a validated fatigue classifier and must not be treated as a medical or diagnostic tool.

## Current features

- Tkinter desktop GUI.
- Live webcam preview using OpenCV.
- Separate voice sample recording and analysis module.
- Basic pitch estimation with `librosa` and RMS energy calculation.

## Current limitations

- The eye-fatigue function currently returns a fixed placeholder value. No eye-landmark tracking, blink detection, Eye Aspect Ratio (EAR), or trained deep-learning model is included yet.
- The voice module uses experimental fixed thresholds. Results can vary with microphone, background noise, speaker, and recording conditions.
- No model weights or training dataset are included in this repository.
- This prototype is for learning and experimentation only, not for health, safety, or clinical decisions.

## Tech stack

- Python
- Tkinter
- OpenCV
- NumPy
- librosa
- sounddevice
- Pillow

## Setup

Python 3.10 or later is recommended.

1. Clone the repository:

   ```bash
   git clone https://github.com/RJDP11/Eye-Based-Mental-Fatigue-Detection.git
   cd Eye-Based-Mental-Fatigue-Detection
   ```

2. Create and activate a virtual environment:

   **Windows (PowerShell):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS/Linux:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the desktop application:

   ```bash
   python gui_app.py
   ```

Allow camera and microphone access when prompted. The voice check records a short audio sample when you click **Check Voice**.

## Planned work

- Implement eye-landmark detection and blink analysis.
- Add a documented fatigue estimation method and evaluate it on suitable data.
- Improve voice feature extraction and validate any classification approach.
- Add tests, usage screenshots, and reproducible evaluation results.

## Disclaimer

This software is an educational prototype. It does not diagnose, prevent, or treat any condition and should not be used to determine whether someone is fit to drive, work, or perform safety-critical tasks.
