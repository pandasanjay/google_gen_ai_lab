import os
from google import genai
from google.genai.types import HttpOptions, Part

def analyze_bouquet_image(image_path):
    """
    Analyzes the bouquet image and generates streaming birthday wishes
    based on the visual content.
    """
    # 1. Initialize the Client
    # Replace 'YOUR_PROJECT_ID' and 'YOUR_LOCATION'
    client = genai.Client(
        vertexai=True,
        location="us-central1",
        http_options=HttpOptions(api_version="v1") # Example usage of HttpOptions
    )

    # 2. Prepare the Image Part
    # Read the local file generated in the previous step
    if not os.path.exists(image_path):
        print(f"Error: File {image_path} not found.")
        return

    with open(image_path, "rb") as f:
        image_bytes = f.read()

    # Create a Part object for the image
    image_part = Part.from_bytes(
        data=image_bytes,
        mime_type="image/jpeg"
    )

    # 3. Define the Prompt
    prompt = "Look at this image of a bouquet. Based on the specific flowers present, write a warm and poetic birthday wish."

    print("\n--- Generating Birthday Wishes (Streaming) ---\n")

    # 4. Generate Content with Streaming enabled
    # We use gemini-2.0-flash for fast vision analysis
    response_stream = client.models.generate_content_stream(
        model="gemini-2.0-flash",
        contents=[prompt, image_part]
    )

    # 5. Process the stream as chunks are generated
    for chunk in response_stream:
        if chunk.text:
            print(chunk.text, end="", flush=True)
    
    print("\n\n--- Analysis Complete ---")

# Execution context
if __name__ == "__main__":
    # Assuming 'bouquet_image.jpg' was created by the previous function
    target_image = "bouquet_challenge.jpg"
    analyze_bouquet_image(target_image)