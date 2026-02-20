# Google Gen AI Lab

Solution for the final challenge lab: https://www.skills.google/course_templates/1076/labs/584321

AI Studio chat session illustrating how to generate code and troubleshoot issues using GenAI Studio:
https://aistudio.google.com/app/prompts?state=%7B%22ids%22:%5B%221VXliC6ZcUPO1kMLLOJE1VzJYzM07OANV%22%5D,%22action%22:%22open%22,%22userId%22:%22105397431651147759380%22,%22resourceKeys%22:%7B%7D%7D&usp=sharing

Hands-on lab exploring Google's generative AI capabilities using **Vertex AI Imagen 3.0** for image generation and **Gemini 2.0 Flash** for multimodal image analysis.

## Tasks

| Task | Script | Description |
|------|--------|-------------|
| 1 | `task1_analyze_bouquet_image.py` | Analyzes a bouquet image using **Gemini 2.0 Flash** and generates streaming birthday wishes based on the flowers detected. |
| 2 | `task2_generate_bouquet_image.py` | Generates a bouquet image (2 sunflowers + 3 roses) using **Imagen 3.0** and saves it locally. |

## Prerequisites

- Python 3
- A Google Cloud project with Vertex AI API enabled
- Authenticated via `gcloud auth application-default login`

## Setup

```bash
pip3 install google-cloud-aiplatform google-genai Pillow
```

> **Note:** You do not need to set a `project_id` — it is auto-initiated from your default `gcloud` configuration.

## Module Usage

- `google-cloud-aiplatform`: Provides the Vertex AI SDK used by `task2_generate_bouquet_image.py` (`vertexai` + `ImageGenerationModel`) to call Imagen 3.0 and generate images.
- `google-genai`: Provides the Google Gen AI client used by `task1_analyze_bouquet_image.py` (`genai.Client`, `Part`) to send image + prompt to Gemini 2.0 Flash and stream text output.
- `Pillow`: Image-processing library dependency used by the image SDK stack and useful for local image handling workflows.

## Example: Use AI Studio for Code + Debugging

1. Open the shared prompt in AI Studio.
2. Ask AI Studio to generate the two scripts for this lab (`task2_generate_bouquet_image.py`, then `task1_analyze_bouquet_image.py`).
3. Paste generated code into local files and run with Python 3.
4. If you get an error, copy the full traceback into AI Studio and ask for a fix.
5. Apply the fix, rerun, and repeat until both scripts run successfully.

Suggested debug prompt format:

```text
I am running this lab with python3 and these dependencies:
pip3 install google-cloud-aiplatform google-genai Pillow

This is the error:
<paste full traceback>

This is my current code:
<paste relevant file>

Please provide a minimal fix and explain why it failed.
```

## Usage

### Task 2 — Generate a Bouquet Image

Run this first to create the image that Task 1 will analyze:

```bash
python3 task2_generate_bouquet_image.py
```

This generates `bouquet_challenge.jpg` in the current directory using the Imagen 3.0 model.

### Task 1 — Analyze the Bouquet Image

```bash
python3 task1_analyze_bouquet_image.py
```

This reads `bouquet_challenge.jpg`, sends it to Gemini 2.0 Flash, and streams a poetic birthday wish based on the flowers in the image.

## Reference

- [Google AI Studio](https://aistudio.google.com/)
- [Vertex AI Imagen documentation](https://cloud.google.com/vertex-ai/generative-ai/docs/image/overview)
- [Gemini API documentation](https://cloud.google.com/vertex-ai/generative-ai/docs/multimodal/overview)
