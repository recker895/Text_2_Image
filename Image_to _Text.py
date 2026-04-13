from diffusers import StableDiffusionPipeline
import torch

model_id = "runwayml/stable-diffusion-v1-5"

pipe = StableDiffusionPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float16
)

pipe = pipe.to("cuda")  # use "cpu" if no GPU

prompt = "A hyper-realistic humanoid robot working in a futuristic lab, cinematic lighting"

image = pipe(prompt).images[0]

image.save("generated.png")