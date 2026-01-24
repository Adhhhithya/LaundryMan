import requests
import os
import sys

def test_health():
    try:
        response = requests.get("http://127.0.0.1:8000/")
        if response.status_code == 200:
            print(f"[PASS] Health check: {response.json()}")
        else:
            print(f"[FAIL] Health check status: {response.status_code}")
    except Exception as e:
        print(f"[FAIL] Health check exception: {e}")

def test_analyze():
    url = "http://127.0.0.1:8000/analyze"
    # Ensure we have a test image
    image_path = "test_real.jpg" 
    if not os.path.exists(image_path):
        # Try png if jpg not found
        image_path = "test_real.png"
    
    if not os.path.exists(image_path):
        print(f"[SKIP] No test image found at {image_path}")
        return

    print(f"Testing with image: {image_path}")
    files = {'file': open(image_path, 'rb')}
    
    try:
        response = requests.post(url, files=files)
        if response.status_code == 200:
            data = response.json()
            print("[PASS] Analysis successful!")
            print(f"  Fabric: {data.get('fabric')}")
            print(f"  Attributes: {data.get('attributes')}")
            print(f"  Rules: {data.get('care_instructions')}")
            print(f"  Explanation: {data.get('explanation')}")
        else:
            print(f"[FAIL] Analysis failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[FAIL] Analysis exception: {e}")

if __name__ == "__main__":
    print("--- Starting MVP Verification ---")
    test_health()
    test_analyze()
    print("--- End Verification ---")
