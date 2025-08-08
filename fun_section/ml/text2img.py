


from diffusers import StableDiffusionPipeline
import torch

# def load_model():
#     device = "cuda" if torch.cuda.is_available() else "cpu"
#     pipe = StableDiffusionPipeline.from_pretrained(
#         "stabilityai/sd-turbo",
#         torch_dtype=torch.float16 if device == "cuda" else torch.float32,
#         variant="fp16" if device == "cuda" else None
#     ).to(device)
#     return pipe

def load_model():
    import time
    start = time.time()
    print("Detecting device...")
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")

    print("Loading pipeline...")
    pipe = StableDiffusionPipeline.from_pretrained(
        "stabilityai/sd-turbo",
        torch_dtype=torch.float16 if device == "cuda" else torch.float32,
        variant="fp16" if device == "cuda" else None,
        progress_bar=False
    ).to(device)
    print(f"✅ Model loaded in {time.time() - start:.2f} seconds.")
    return pipe


# STYLE_PRESETS = {
#     "Realistic": "ultra realistic, 8k, high detail, photographic, sharp focus",
#     "Anime": "anime style, vibrant colors, sharp lines, studio ghibli style",
#     "Oil Painting": "oil painting on canvas, textured brush strokes, renaissance art",
#     "Cyberpunk": "cyberpunk style, neon lights, futuristic, high contrast",
#     "Cartoon": "cartoon style, bold outlines, bright colors, whimsical"
# }
STYLE_PRESETS = {
    "Realistic": "ultra realistic, 8k, high detail, photographic, sharp focus",
    "Anime": "anime style, vibrant colors, sharp lines, studio ghibli style",
    "Oil Painting": "oil painting on canvas, textured brush strokes, renaissance art",
    "Cyberpunk": "cyberpunk style, neon lights, futuristic, high contrast",
    "Cartoon": "cartoon style, bold outlines, bright colors, whimsical",

    # 🎨 Additional Styles
    "Fantasy": "fantasy style, ethereal lighting, magical elements, dreamlike, concept art",
    "Pixel Art": "pixel art style, 8-bit graphics, retro game design, low resolution",
    "Sketch": "pencil sketch, hand drawn, monochrome, minimal shading",
    "Watercolor": "watercolor painting, soft edges, flowing paint, paper texture",
    "Low Poly": "low poly 3D, geometric shapes, simplified design, pastel tones",
    "Noir": "film noir style, black and white, high contrast, moody lighting",
    "Steampunk": "steampunk style, gears and brass, Victorian era, retro-futuristic",
    "3D Render": "3D render, hyperrealistic, ray traced, Blender render style",
    "Ink Art": "ink drawing, heavy lines, stippling, vintage book illustration",
    "Minimalist": "minimalist design, simple shapes, flat colors, clean layout",
}


def generate_image(pipe, prompt, quality, style):
    steps = 7 if quality == "SD" else 25

    style_prefix = STYLE_PRESETS.get(style, "")
    full_prompt = f"{style_prefix}, {prompt}" if style_prefix else prompt

    image = pipe(full_prompt, num_inference_steps=steps, guidance_scale=1.0).images[0]
    return image

# def generate_image(pipe, prompt, quality, style):
#     steps = 7 if quality == "SD" else 15  # fewer steps for SD, more for HD

#     # Optional: Add style-based enhancement (can be expanded later)
#     if style == "Cartoon":
#         prompt = f"cartoon style, {prompt}"
#     elif style == "Anime":
#         prompt = f"anime style, {prompt}"
#     elif style == "Realistic":
#         prompt = f"realistic, {prompt}"

#     image = pipe(prompt, num_inference_steps=steps, guidance_scale=1.0).images[0]
#     return image

