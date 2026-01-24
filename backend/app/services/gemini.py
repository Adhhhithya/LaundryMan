import os
import google.generativeai as genai

_api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
if _api_key:
    genai.configure(api_key=_api_key)

_model = None

def _get_model():
    global _model
    if _model is not None:
        return _model
    # Fallback to a broadly available model name if specific one is unavailable
    try:
        _model = genai.GenerativeModel("gemini-2.0-flash")
    except Exception:
        _model = genai.GenerativeModel("gemini-1.5-flash")
    return _model


def infer_soft_attributes(fabric: str, confidence: float) -> str:
    if not _api_key:
        return "Gemini API key not configured. Set GOOGLE_API_KEY environment variable."
    prompt = f"""
You are a laundry care assistant.

Fabric: {fabric}
Confidence: {confidence}

Infer:
1. Thickness (thin / medium / thick)
2. Texture (soft / rough / smooth)
3. Give a 2-line explanation why special care is needed
"""
    try:
        model = _get_model()
        response = model.generate_content(prompt)
        return getattr(response, "text", str(response))
    except Exception as e:
        return f"Gemini inference failed: {e}"
