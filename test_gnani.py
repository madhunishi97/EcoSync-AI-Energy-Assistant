
import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GNANI_API_KEY")

if not api_key:
    print("API key not found. Check your .env file.")
    raise SystemExit

url = "https://api.vachana.ai/api/v1/tts/inference"

payload = {
    "text": "Welcome to EcoSync. Let us improve energy efficiency.",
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

headers = {
    "X-API-Key-ID": api_key,
    "Content-Type": "application/json"
}

try:
    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=60
    )

    if response.status_code == 200:
        with open("ecosync_voice.wav", "wb") as audio:
            audio.write(response.content)
        print("Success! Audio saved as ecosync_voice.wav")
    else:
        print("Request failed:", response.status_code)
        print(response.text)

except requests.RequestException as error:
    print("Connection error:", error)
