import tkinter as tk
from PIL import Image, ImageTk
import cv2
import voice_module

# Placeholder: eye-fatigue detection is not implemented yet.
eye_fatigue = False


def detect_fatigue():
    """Return the current eye-fatigue flag (placeholder implementation)."""
    return bool(eye_fatigue)


def check_voice():
    voice_fatigued = voice_module.get_voice_fatigue()
    if voice_fatigued:
        status_label.config(text="Voice: FATIGUE", fg="red")
    else:
        status_label.config(text="Voice: NORMAL", fg="green")


def update_frame():
    ret, frame = cap.read()
    if not ret:
        status_label.config(text="Camera frame unavailable", fg="orange")
        return

    frame = cv2.resize(frame, (500, 350))
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    image = Image.fromarray(frame_rgb)
    image_tk = ImageTk.PhotoImage(image=image)

    video_label.imgtk = image_tk
    video_label.configure(image=image_tk)

    if detect_fatigue():
        status_label.config(text="Status: FATIGUE", fg="red")
    else:
        status_label.config(text="Status: NORMAL", fg="green")

    root.after(10, update_frame)


root = tk.Tk()
root.title("Fatigue Detection System")

video_label = tk.Label(root)
video_label.pack()

status_label = tk.Label(root, text="Status: ---", font=("Arial", 16))
status_label.pack()

voice_button = tk.Button(root, text="Check Voice", command=check_voice)
voice_button.pack()

# Uses the default webcam. Change 0 if your camera has a different index.
cap = cv2.VideoCapture(0)

try:
    update_frame()
    root.mainloop()
finally:
    cap.release()
