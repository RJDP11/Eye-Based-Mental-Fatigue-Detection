import librosa
import numpy as np
import sounddevice as sd


def get_voice_fatigue():
    """Record a short voice sample and apply a basic heuristic.

    This is an experimental threshold-based heuristic, not a validated
    fatigue classifier or medical assessment.
    """
    duration = 3
    sample_rate = 22050

    print("Speak for 3 seconds...")
    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
    )
    sd.wait()

    signal = audio.flatten()

    pitch = np.mean(librosa.yin(signal, fmin=50, fmax=300))
    energy = np.mean(librosa.feature.rms(y=signal))

    print(f"Pitch: {pitch:.2f}")
    print(f"Energy: {energy:.5f}")

    # Basic experimental thresholds; these do not establish fatigue.
    return bool(pitch < 120 or energy < 0.02)


if __name__ == "__main__":
    if get_voice_fatigue():
        print("Voice heuristic indicates possible fatigue")
    else:
        print("Voice heuristic indicates normal state")
