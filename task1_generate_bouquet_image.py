import vertexai
from vertexai.preview.vision_models import ImageGenerationModel

def generate_bouquet_image(prompt):
    """
    Generates an image using the imagen-3.0-generate-002 model 
    and saves it to the local file system.
    """
    # Initialize Vertex AI
    # Replace 'YOUR_PROJECT_ID' and 'YOUR_LOCATION' (e.g., 'us-central1')
    vertexai.init(location="us-west1")

    print(f"Loading model and generating image for: '{prompt}'...")

    # Load the specific Imagen 3.0 model
    model = ImageGenerationModel.from_pretrained("imagen-3.0-generate-002")

    # Generate the image
    # Note: number_of_images=1 is the default, but explicitly set for clarity
    images = model.generate_images(
        prompt=prompt,
        number_of_images=1,
        add_watermark=False  # Optional: Set to True to include a digital watermark
    )

    # Store the image locally
    if images:
        output_file = "bouquet_challenge.jpg"
        images[0].save(location=output_file)
        print(f"Success! Bouquet image saved locally as: {output_file}")
    else:
        print("Image generation failed. Please check your project settings or prompt.")

# Challenge Execution
if __name__ == "__main__":
    challenge_prompt = "Create an image containing a bouquet of 2 sunflowers and 3 roses."
    generate_bouquet_image(challenge_prompt)