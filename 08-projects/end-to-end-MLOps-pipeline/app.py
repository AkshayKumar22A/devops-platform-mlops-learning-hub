"""Flask interface for the Olivetti face classifier."""

import base64
from io import BytesIO
from pathlib import Path

import joblib
import numpy as np
from flask import (
    Flask,
    jsonify,
    render_template,
    request,
)
from PIL import Image, UnidentifiedImageError
from werkzeug.exceptions import RequestEntityTooLarge


PROJECT_DIR = Path(__file__).resolve().parent
MODEL_PATH = PROJECT_DIR / "models" / "savedmodel.joblib"
ALLOWED_EXTENSIONS = {".bmp", ".gif", ".jpeg", ".jpg", ".png"}
MAX_UPLOAD_BYTES = 5 * 1024 * 1024
MAX_REQUEST_BYTES = MAX_UPLOAD_BYTES + 64 * 1024

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_REQUEST_BYTES

model = None
classes = np.array([])
if MODEL_PATH.is_file():
    model = joblib.load(MODEL_PATH)
    classes = model.classes_
else:
    app.logger.warning(
        "Model file not found at %s; train the model before serving.", MODEL_PATH
    )


class InvalidImageError(ValueError):
    """Raised when an upload is not a supported, decodable image."""


def preprocess_image(image_data: bytes) -> tuple[np.ndarray, str]:
    """Return normalized model features and a small, safe browser preview."""
    try:
        with Image.open(BytesIO(image_data)) as image:
            if image.width > 4096 or image.height > 4096:
                raise InvalidImageError("Image dimensions must be 4096x4096 or smaller.")
            grayscale = image.convert("L").resize((64, 64))
            pixels = np.asarray(grayscale, dtype=np.float32) / 255.0
            preview = BytesIO()
            grayscale.save(preview, format="PNG")
    except (Image.DecompressionBombError, OSError, UnidentifiedImageError) as error:
        raise InvalidImageError("Upload a valid image file.") from error

    preview_data = base64.b64encode(preview.getvalue()).decode("ascii")
    return pixels.reshape(1, 64 * 64), f"data:image/png;base64,{preview_data}"


@app.errorhandler(RequestEntityTooLarge)
def handle_large_upload(_error):
    return render_error("Image uploads must be 5 MB or smaller.", 413)


def render_error(message: str, status: int = 400):
    return render_template("index.html", error=message), status


@app.get("/healthz")
def health():
    return jsonify({"status": "ok"})


@app.get("/readyz")
def readiness():
    if model is None:
        return jsonify({"status": "not-ready"}), 503
    return jsonify({"status": "ready"})


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template("index.html")

    if model is None:
        return render_error(
            "The classifier is unavailable. Run train.py before serving.", 503
        )

    image_file = request.files.get("image")
    if image_file is None or not image_file.filename:
        return render_error("Choose an image to upload.")

    extension = Path(image_file.filename).suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        return render_error("Upload a PNG, JPEG, GIF, or BMP image.")

    image_data = image_file.stream.read(MAX_UPLOAD_BYTES + 1)
    if len(image_data) > MAX_UPLOAD_BYTES:
        return render_error("Image uploads must be 5 MB or smaller.")

    try:
        features, preview = preprocess_image(image_data)
    except InvalidImageError as error:
        return render_error(str(error))

    raw_prediction = model.predict(features)[0]
    final_class = raw_prediction if raw_prediction in classes else "Unknown"
    confidence = float(np.max(model.predict_proba(features)[0]) * 100)

    return render_template(
        "index.html",
        preview=preview,
        prediction=f"Predicted Class: {final_class}",
        confidence=f"{confidence:.2f}",
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=False)
