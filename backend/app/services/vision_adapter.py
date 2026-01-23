import os
import time
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

DEMO_MODE = True  # 🔥 hackathon-safe switch

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.0-flash")

LAST_CALL_TIME = None
MIN_DELAY = 8  # seconds


def analyze_fabric(image_path: str) -> dict:
    global LAST_CALL_TIME

    # ---- DEMO MODE (NO API CALL) ----
    if DEMO_MODE:
        return {
            "fabric_name": "Cotton",
            "confidence": 0.93,
            "wash_temp": 40,
            "spin_speed": 800,
            "detergent_type": "mild",
            "drying_method": "air",
            "risk_level": "low",
            "notes": "Demo-mode Gemini recommendation"
        }

    # ---- REAL API MODE (future) ----
    now = time.time()
    if LAST_CALL_TIME and (now - LAST_CALL_TIME < MIN_DELAY):
        time.sleep(MIN_DELAY - (now - LAST_CALL_TIME))

    LAST_CALL_TIME = time.time()

    try:
        prompt = """
        Analyze the fabric image and respond ONLY in JSON with:
        fabric_name, confidence,
        wash_temp, spin_speed,
        detergent_type, drying_method,
        risk_level, notes
        """

        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return {
            "error": "System busy. Please retry in a few seconds."
        }
