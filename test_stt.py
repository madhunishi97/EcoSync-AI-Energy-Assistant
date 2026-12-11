
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GNANI_API_KEY")

if not API_KEY:
    print("API key not found!")
    exit()

audio_path = input("Enter WAV audio file path: ").strip().strip('"')

if not os.path.exists(audio_path):
    print("Audio file not found!")
    exit()

try:
    with open(audio_path, "rb") as audio:
        response = requests.post(
            "https://api.vachana.ai/stt/v3",
            headers={"X-API-Key-ID": API_KEY},
            files={
                "audio_file": (
                    os.path.basename(audio_path),
                    audio,
                    "audio/wav"
                )
            },
            data={"language_code": "en-IN"},
            timeout=90
        )

    print("Status:", response.status_code)
    print("Response:", response.text[:1000])

except requests.RequestException as error:
    print("Request error:", str(error))
