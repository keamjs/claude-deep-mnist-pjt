"""Flask web app that serves the digit-drawing page and runs predictions."""

import base64
import io
import os

import numpy as np
from flask import Flask, jsonify, render_template, request
from PIL import Image
from tensorflow.keras.models import load_model

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "mnist_cnn.keras")
IMAGE_SIZE = 28

app = Flask(__name__)
model = load_model(MODEL_PATH)


def decode_canvas_image(data_url):
    """Convert a base64 PNG data URL from the browser canvas into a model-ready array."""
    header, encoded = data_url.split(",", 1)
    image_bytes = base64.b64decode(encoded)
    image = Image.open(io.BytesIO(image_bytes)).convert("L")
    image = image.resize((IMAGE_SIZE, IMAGE_SIZE), Image.LANCZOS)
    arr = np.array(image, dtype="float32") / 255.0
    return arr.reshape(1, IMAGE_SIZE, IMAGE_SIZE, 1)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(silent=True)
    if not payload or "image" not in payload:
        return jsonify({"error": "Missing 'image' field"}), 400

    arr = decode_canvas_image(payload["image"])
    predictions = model.predict(arr, verbose=0)[0]
    digit = int(np.argmax(predictions))
    confidence = float(predictions[digit]) * 100

    return jsonify({
        "digit": digit,
        "confidence": round(confidence, 2),
        "probabilities": [round(float(p) * 100, 2) for p in predictions],
    })


if __name__ == "__main__":
    # debug=False: avoids the reloader spawning a second process and losing
    # the debugger PIN when launched without a console (double-click / pythonw).
    app.run(debug=False, port=5000)
