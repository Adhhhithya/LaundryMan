from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
import uuid
from dotenv import load_dotenv

load_dotenv()

# Import our modules
from fabric_detection.detector import detect_fabric
from gemini import infer_soft_attributes
from rules import get_laundry_rules

app = FastAPI(title="LaundryMan Backend MVP")

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
#config
TEMP_DIR = "tmp_uploads"
os.makedirs(TEMP_DIR, exist_ok=True)

@app.post("/analyze")
async def analyze_laundry(file: UploadFile = File(...)):
    try:
        # 1. Save file temporarily
        file_ext = file.filename.split(".")[-1]
        filename = f"{uuid.uuid4()}.{file_ext}"
        filepath = os.path.join(TEMP_DIR, filename)
        
        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # 2. Fabric Detection (Local TextileNet)
        detection_result = detect_fabric(filepath)
        fabric_type = detection_result["fabric"]
        confidence = detection_result["confidence"]
        
        # 3. Gemini Inference (Soft Attributes)
        # Only call if we have a valid detection, otherwise Gemini might be confused but we can still try
        gemini_result = infer_soft_attributes(fabric_type, confidence)
        
        thickness = gemini_result.get("thickness", "Medium")
        # texture = gemini_result.get("texture", "Soft") # Not used in rules yet but returned
        
        # 4. Rule Engine
        care_instructions = get_laundry_rules(fabric_type, thickness)
        
        # 5. Cleanup
        os.remove(filepath)
        
        # 6. Response
        return {
            "fabric": {
                "type": fabric_type,
                "confidence": confidence
            },
            "attributes": gemini_result,
            "care_instructions": care_instructions,
            "explanation": gemini_result.get("explanation", "No explanation provided.")
        }
        
    except Exception as e:
        # Cleanup if failed
        if 'filepath' in locals() and os.path.exists(filepath):
            os.remove(filepath)
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def health_check():
    return {"status": "running", "service": "LaundryMan Backend"}
