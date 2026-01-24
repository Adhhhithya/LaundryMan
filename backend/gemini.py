import os
import google.generativeai as genai
import json

# Configure API Key - In production this should be in env var
# For this MVP we expect GOOGLE_API_KEY environment variable to be set
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

generation_config = {
  "temperature": 0.3,
  "top_p": 0.95,
  "top_k": 40,
  "max_output_tokens": 8192,
  "response_mime_type": "application/json",
}

model = genai.GenerativeModel(
  model_name="gemini-2.0-flash-exp",
  generation_config=generation_config,
)

def infer_soft_attributes(fabric: str, confidence: float) -> dict:
    prompt = f"""
    You are an expert fabric analyst.
    I have detected a fabric as '{fabric}' with {confidence*100:.1f}% confidence using a computer vision model.
    
    Please infer the likely 'thickness' and 'texture' of this fabric typically.
    Also provide a short 2-line explanation suitable for a user.
    
    Do NOT give washing instructions. Just physical attributes.
    
    Output JSON schema:
    {{
        "thickness": "Thin" | "Medium" | "Thick",
        "texture": "Soft" | "Rough" | "Smooth" | "Crisp",
        "explanation": "string"
    }}
    """
    
    try:
        response = model.generate_content(prompt)
        return json.loads(response.text)
    except Exception as e:
        print(f"Gemini Error: {e}")
        # Fallback
        return {
            "thickness": "Medium",
            "texture": "Soft",
            "explanation": "Could not analyze attributes at this time."
        }
