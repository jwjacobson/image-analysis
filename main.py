from gradio_client import Client, handle_file
import os

def analyze_image(image_path, style="descriptive", length="long"):
    prompts = {
        "descriptive": "Write a {length} detailed description for this image.",
        "straightforward": "Write a {length} straightforward description for this image.", 
        "artistic": "Analyze this image like an art critic would with information about its composition, style, symbolism, the use of color, light, any artistic movement it might belong to, etc. Keep it {length}."
    }
    
    prompt = prompts.get(style, prompts["descriptive"]).format(length=length)
    
    client = Client("fancyfeast/joy-caption-beta-one")
    result = client.predict(
        handle_file(image_path),
        prompt,
        # Optional arguments for fine tuning results
        # 0.6, # Temperature, 0-2: lower = more deterministic, higher = more random 
        # 0.9, # Top-p, 0-2: lower = more predictable, higher = more creative
        # 512, # Maximum new tokens - model stops generating after this
        # False, # Log the query to Joycaption or not
        api_name="/chat_joycaption"
    )
    
    if isinstance(result, str):
        return result.strip()
    elif isinstance(result, list) and result:
        return str(result[-1]).strip()
    else:
        return str(result).strip()

def main():
    image_path = input("\nEnter image path: ")
    
    print("\nStyle: (1) descriptive  (2) straightforward  (3) artistic")
    style_choice = input("Choose style (1-3, default 1): ").strip()
    styles = {"1": "descriptive", "2": "straightforward", "3": "artistic"}
    style = styles.get(style_choice, "descriptive")
    
    print("\nLength: (1) short  (2) medium  (3) long")
    length_choice = input("Choose length (1-3, default 3): ").strip()
    lengths = {"1": "short", "2": "medium", "3": "long"}
    length = lengths.get(length_choice, "long")
    
    caption = analyze_image(image_path, style, length)
    print("\n", caption)

if __name__ == "__main__":
    main()