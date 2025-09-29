import base64
import requests
from decouple import config

API_KEY = config("GOOGLE_VISION_API_KEY")
API_URL = f"https://vision.googleapis.com/v1/images:annotate?key={API_KEY}"

def analyze_image(image_path):
    with open(image_path, "rb") as f:
        image_content = base64.b64encode(f.read()).decode()
    
    payload = {
        "requests": [{
            "image": {"content": image_content},
            "features": [
                {"type": "LABEL_DETECTION", "maxResults": 5},
                {"type": "TEXT_DETECTION"},
                {"type": "OBJECT_LOCALIZATION", "maxResults": 5}
            ]
        }]
    }
    
    response = requests.post(API_URL, json=payload)
    result = response.json()["responses"][0]
    
    labels = [label["description"] for label in result.get("labelAnnotations", [])]
    text = result.get("textAnnotations", [{}])[0].get("description", "").strip()
    objects = [obj["name"] for obj in result.get("localizedObjectAnnotations", [])]
    
    parts = []
    if labels: parts.append(f"Labels: {', '.join(labels)}")
    if text: parts.append(f"Text: {text}")
    if objects: parts.append(f"Objects: {', '.join(objects)}")
    
    return "\n".join(parts) or "No features detected"


if __name__ == "__main__": 
    image_path = input("Enter image path: ")
    print("\nAnalysis:")
    print(analyze_image(image_path))