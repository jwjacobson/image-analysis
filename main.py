import base64
import io

from decouple import config
from PIL import Image
import requests

API_KEY = config("GOOGLE_VISION_API_KEY")
API_URL = f"https://vision.googleapis.com/v1/images:annotate?key={API_KEY}"

def analyze_image(image_path):
    with open(image_path, "rb") as image_file:
        image_content = base64.b64encode(image_file.read()).decode()
    
    payload = {
        "requests": [
            {
                "image": {
                    "content": image_content
                },
                "features": [
                    {"type": "LABEL_DETECTION", "maxResults": 5},
                    {"type": "TEXT_DETECTION"},
                    {"type": "OBJECT_LOCALIZATION", "maxResults": 5}
                ]
            }
        ]
    }
    
    response = requests.post(API_URL, json=payload)
    
    if response.status_code == 200:
        result = response.json()
        return result
    else:
        print(f"Error: {response.status_code}")
        return None

def describe_image(analysis_result):
    if not analysis_result or "responses" not in analysis_result:
        return "Could not analyze the image."
    
    response = analysis_result["responses"][0]
    description = []
    
    if "labelAnnotations" in response:
        labels = [label["description"] for label in response["labelAnnotations"]]
        description.append(f"I can see: {', '.join(labels)}")
    
    if "textAnnotations" in response:
        text = response["textAnnotations"][0]["description"].strip()
        description.append(f"Text found: {text}")
    
    if "localizedObjectAnnotations" in response:
        objects = [obj["name"] for obj in response["localizedObjectAnnotations"]]
        description.append(f"Objects detected: {', '.join(objects)}")
    
    return "\n".join(description) if description else "No clear features detected."

image_path = input("Enter the path to your image: ")

try:
    analysis = analyze_image(image_path)
    
    if analysis:
        description = describe_image(analysis)
        print("\nImage Analysis:")
        print(description)
        
        
except FileNotFoundError:
    print("Image file not found. Please check the path.")
except Exception as e:
    print(f"An error occurred: {e}")