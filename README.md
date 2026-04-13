# Text-to-Image Generation using Stable Diffusion

This project demonstrates how to generate high-quality images from text prompts using Stable Diffusion (v1.5) and the Hugging Face diffusers library.

Overview

This script converts a natural language prompt into a realistic image using a latent diffusion model.

It uses:
- CLIP (text encoder)
- UNet (denoising network)
- VAE (image decoder)

Requirements

Install dependencies:

pip install diffusers transformers accelerate torch

Usage

Run the script:

python generate.py

Example Prompt

prompt = "A hyper-realistic humanoid robot working in a futuristic lab, cinematic lighting"

Key Parameters

num_inference_steps: Controls quality (higher = better but slower)
guidance_scale: Controls how strongly the model follows the prompt
negative_prompt: Helps remove unwanted artifacts

Output

The generated image is saved as:

generated.png

GPU Acceleration

For best performance:

pipe.to("cuda")

If no GPU is available:

pipe.to("cpu")

How It Works

1. Start with random noise
2. Iteratively denoise using text guidance
3. Convert latent representation into an image

Future Improvements

- Fine-tuning with LoRA or DreamBooth
- Custom datasets
- Web interface (Gradio or Streamlit)
- Integration with multimodal systems

License

This project uses Stable Diffusion under its respective license.