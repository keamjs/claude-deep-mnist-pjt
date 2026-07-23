# web_version

Web version of the handwritten digit recognizer. The parent directory
(`..`) has the original desktop version (`recognize_app.py`, tkinter).
This folder is a self-contained Flask app that serves the same
functionality in a browser.

## Layout

- `app.py` — Flask server. Loads `model/mnist_cnn.keras` once at startup;
  `POST /predict` accepts `{"image": "data:image/png;base64,..."}` from the
  canvas and returns the predicted digit, confidence, and the full
  per-digit probability array.
- `templates/index.html` — page shell.
- `static/script.js` — canvas drawing (mouse + touch) and the fetch call
  to `/predict`.
- `static/style.css` — styling, including the 0-9 probability bar chart
  (light/dark theme variables at the top of the file).
- `model/mnist_cnn.keras` — a copy of the trained model. It is copied
  from `../mnist_cnn.keras`, not generated here. If the parent model is
  retrained (`../train_model.py`), re-copy it into `model/` to update
  this app.

## Running

Double-click `Run_Web_Version.bat` in Explorer — it launches `app.py` with
`pyw` (no console window), polls `http://127.0.0.1:5000` with `curl` until
the server responds, then opens it in the default browser.

Or manually:

```
pip install -r requirements.txt
python app.py
```

Then open `http://localhost:5000`.

`app.py` runs with `debug=False` on purpose: `debug=True`'s reloader spawns
a second process and its interactive debugger PIN would print to a console
that doesn't exist when launched via `pyw`/double-click. Turn `debug=True`
back on temporarily only for interactive `python app.py` development sessions.

## Conventions

- Code comments are English-only, matching the parent project.
- Canvas is drawn white-on-black (not inverted) to match MNIST's own
  pixel convention directly — no invert step needed before resizing to
  28x28 in `decode_canvas_image()`.
- Keep this app's dependencies limited to what's in `requirements.txt`;
  it should remain runnable independently of the desktop version.
