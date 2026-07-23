"""Tkinter GUI that lets the user draw a digit and recognizes it with the trained CNN."""

import os
import tkinter as tk
from tkinter import messagebox

import numpy as np
from PIL import Image, ImageDraw
from tensorflow.keras.models import load_model

# Resolve paths relative to this script's own folder so double-clicking
# works regardless of the current working directory Explorer starts in.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "mnist_cnn.keras")
CANVAS_SIZE = 280  # on-screen drawing area (pixels)
IMAGE_SIZE = 28    # size expected by the MNIST model
BRUSH_RADIUS = 8


class DigitRecognizerApp:
    def __init__(self, root, model):
        self.model = model
        self.root = root
        self.root.title("Handwritten Digit Recognizer")

        # Canvas the user draws on.
        self.canvas = tk.Canvas(
            root, width=CANVAS_SIZE, height=CANVAS_SIZE, bg="black", cursor="cross"
        )
        self.canvas.grid(row=0, column=0, columnspan=2, padx=10, pady=10)
        self.canvas.bind("<B1-Motion>", self.paint)
        self.canvas.bind("<ButtonRelease-1>", self.reset_stroke)

        # Offscreen image mirrors the canvas so it can be fed to the model.
        self.image = Image.new("L", (CANVAS_SIZE, CANVAS_SIZE), color=0)
        self.draw = ImageDraw.Draw(self.image)
        self.last_x, self.last_y = None, None

        self.result_var = tk.StringVar(value="Draw a digit (0-9)")
        result_label = tk.Label(
            root, textvariable=self.result_var, font=("Segoe UI", 16)
        )
        result_label.grid(row=1, column=0, columnspan=2, pady=(0, 10))

        predict_btn = tk.Button(root, text="Predict", command=self.predict)
        predict_btn.grid(row=2, column=0, sticky="ew", padx=10, pady=(0, 10))

        clear_btn = tk.Button(root, text="Clear", command=self.clear)
        clear_btn.grid(row=2, column=1, sticky="ew", padx=10, pady=(0, 10))

    def paint(self, event):
        x, y = event.x, event.y
        if self.last_x is not None:
            self.canvas.create_line(
                self.last_x, self.last_y, x, y,
                width=BRUSH_RADIUS * 2, fill="white",
                capstyle=tk.ROUND, smooth=True,
            )
            self.draw.line(
                [self.last_x, self.last_y, x, y],
                fill=255, width=BRUSH_RADIUS * 2,
            )
        self.last_x, self.last_y = x, y

    def reset_stroke(self, event):
        self.last_x, self.last_y = None, None

    def clear(self):
        self.canvas.delete("all")
        self.draw.rectangle([0, 0, CANVAS_SIZE, CANVAS_SIZE], fill=0)
        self.result_var.set("Draw a digit (0-9)")

    def preprocess(self):
        """Resize the drawn image down to the 28x28 format the model expects."""
        small = self.image.resize((IMAGE_SIZE, IMAGE_SIZE), Image.LANCZOS)
        arr = np.array(small, dtype="float32") / 255.0
        arr = arr.reshape(1, IMAGE_SIZE, IMAGE_SIZE, 1)
        return arr

    def predict(self):
        arr = self.preprocess()
        predictions = self.model.predict(arr, verbose=0)[0]
        digit = int(np.argmax(predictions))
        confidence = float(predictions[digit]) * 100
        self.result_var.set(f"Prediction: {digit}  ({confidence:.1f}% confidence)")


def main():
    # When launched via pythonw (no console), errors must be shown in a
    # dialog instead of a traceback, otherwise the app would fail silently.
    try:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                f"Model file not found:\n{MODEL_PATH}\n\nRun train_model.py first."
            )
        model = load_model(MODEL_PATH)

        root = tk.Tk()
        DigitRecognizerApp(root, model)
        root.mainloop()
    except Exception as exc:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Digit Recognizer - Error", str(exc))
        raise


if __name__ == "__main__":
    main()
