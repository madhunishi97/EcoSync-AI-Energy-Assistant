
import os
import requests
from dotenv import load_dotenv
from flask import Flask, jsonify, request, send_file, send_from_directory
from io import BytesIO

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("GNANI_API_KEY")


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/api/stt", methods=["POST"])
def speech_to_text():

    if not API_KEY:
        return jsonify({"error": "API key not found"}), 500

    if "audio_file" not in request.files:
        return jsonify({"error": "Please upload an audio file"}), 400

    audio = request.files["audio_file"]

    try:
        response = requests.post(
            "https://api.vachana.ai/stt/v3",
            headers={"X-API-Key-ID": API_KEY},
            files={
                "audio_file": (
                    "recording.wav",
                    audio.stream,
                    "audio/wav"
                )
            },
            data={
                "language_code": request.form.get(
                    "language_code", "en-IN"
                )
            },
            timeout=90
        )

        try:
            result = response.json()
        except ValueError:
            result = {
                "error": "STT API returned a non-JSON response",
                "details": response.text[:500]
            }

        if not response.ok:
            return jsonify({
                "error": "Speech recognition failed",
                "details": result
            }), response.status_code

        return jsonify(result), 200

    except requests.RequestException as error:
        return jsonify({
            "error": "Could not connect to speech recognition service",
            "details": str(error)
        }), 502


@app.route("/api/tts", methods=["POST"])
def text_to_speech():

    if not API_KEY:
        return jsonify({"error": "API key not found"}), 500

    data = request.get_json(silent=True) or {}
    text = data.get("text", "").strip()

    if not text:
        return jsonify({"error": "Please provide text"}), 400

    payload = {
        "text": text,
        "voice": "Nalini",
        "model": "timbre-v2.5",
        "language": "en-IN",
        "speed": 1.0,
        "audio_config": {
            "sample_rate": 48000,
            "num_channels": 1,
            "sample_width": 2,
            "encoding": "linear_pcm",
            "container": "wav"
        }
    }

    try:
        response = requests.post(
            "https://api.vachana.ai/api/v1/tts/inference",
            headers={
                "X-API-Key-ID": API_KEY,
                "Content-Type": "application/json"
            },
            json=payload,
            timeout=90
        )

        if not response.ok:
            return jsonify({
                "error": "Voice generation failed",
                "details": response.text[:500]
            }), response.status_code

        content_type = response.headers.get("Content-Type", "")

        if "audio" in content_type or response.content[:4] == b"RIFF":
            return send_file(
                BytesIO(response.content),
                mimetype="audio/wav",
                as_attachment=False,
                download_name="ecosync_voice.wav"
            )

        return jsonify({
            "error": "TTS API did not return audio",
            "details": response.text[:500]
        }), 502

    except requests.RequestException as error:
        return jsonify({
            "error": "Could not connect to voice service",
            "details": str(error)
        }), 502


if __name__ == "__main__":
    app.run(debug=True)
