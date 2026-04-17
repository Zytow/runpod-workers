"""FLUX Klein Worker for RunPod Serverless."""

import base64
import os
import time
from io import BytesIO

import runpod
from diffusers import FluxPipeline
from PIL import Image

# Global model cache
pipeline = None


def load_model():
    """Load and cache the FLUX model globally."""
    global pipeline
    if pipeline is None:
        model_path = os.environ.get("MODEL_PATH", "/runpod-volume/models/flux-klein")
        hf_token = os.environ.get("HUGGING_FACE_HUB_TOKEN")

        pipeline = FluxPipeline.from_pretrained(
            model_path,
            token=hf_token,
            torch_dtype=None,
            variant="fp16",
        )
        pipeline = pipeline.to("cuda")
    return pipeline


def validate_inputs(input_data):
    """Validate and extract input parameters."""
    prompt = input_data.get("prompt")
    if not prompt:
        raise ValueError("prompt is required")

    width = input_data.get("width", 1024)
    height = input_data.get("height", 1024)
    allowed_sizes = [512, 768, 1024, 1280, 1536]
    if width not in allowed_sizes:
        raise ValueError(f"width must be one of {allowed_sizes}")
    if height not in allowed_sizes:
        raise ValueError(f"height must be one of {allowed_sizes}")

    num_inference_steps = input_data.get("num_inference_steps", 4)
    if not 1 <= num_inference_steps <= 8:
        raise ValueError("num_inference_steps must be between 1 and 8")

    guidance_scale = input_data.get("guidance_scale", 0.0)

    seed = input_data.get("seed")
    if seed is not None:
        seed = int(seed)

    return {
        "prompt": prompt,
        "width": width,
        "height": height,
        "num_inference_steps": num_inference_steps,
        "guidance_scale": guidance_scale,
        "seed": seed,
    }


def generate_image(prompt, width, height, num_inference_steps, guidance_scale, seed):
    """Generate image using FLUX pipeline."""
    pipe = load_model()

    generator = None
    if seed is not None:
        import torch
        generator = torch.Generator(device="cuda").manual_seed(seed)
    else:
        import torch
        generator = torch.Generator(device="cuda").manual_seed(int(time.time() * 1000) % (2**32))

    result = pipe(
        prompt=prompt,
        width=width,
        height=height,
        num_inference_steps=num_inference_steps,
        guidance_scale=guidance_scale,
        generator=generator,
    )

    image = result.images[0]
    return image


def handler(job):
    """RunPod handler function."""
    job_input = job["input"]
    start_time = time.time()

    try:
        params = validate_inputs(job_input)
    except ValueError as e:
        return {"error": str(e)}

    try:
        image = generate_image(
            prompt=params["prompt"],
            width=params["width"],
            height=params["height"],
            num_inference_steps=params["num_inference_steps"],
            guidance_scale=params["guidance_scale"],
            seed=params["seed"],
        )

        # Get the seed that was used
        import torch
        if hasattr(pipe, '_generator') and pipe._generator is not None:
            used_seed = int(pipe._generator.initial_seed())
        else:
            used_seed = params["seed"] if params["seed"] is not None else int(time.time() * 1000) % (2**32)

        # Encode image to base64 PNG
        buffer = BytesIO()
        image.save(buffer, format="PNG")
        image_b64 = base64.b64encode(buffer.getvalue()).decode("utf-8")

        inference_time = time.time() - start_time

        return {
            "image": image_b64,
            "seed": used_seed,
            "width": params["width"],
            "height": params["height"],
            "inference_time_seconds": round(inference_time, 2),
        }

    except Exception as e:
        return {"error": f"Generation failed: {str(e)}"}


# Bug fix: 'pipe' referenced before assignment - move the import and fix seed tracking
def generate_image_fixed(prompt, width, height, num_inference_steps, guidance_scale, seed):
    """Generate image using FLUX pipeline with proper seed tracking."""
    import torch
    global pipeline, pipe

    pipe = load_model()

    if seed is not None:
        generator = torch.Generator(device="cuda").manual_seed(seed)
    else:
        generator = torch.Generator(device="cuda").manual_seed(int(time.time() * 1000) % (2**32))

    result = pipe(
        prompt=prompt,
        width=width,
        height=height,
        num_inference_steps=num_inference_steps,
        guidance_scale=guidance_scale,
        generator=generator,
    )

    used_seed = int(generator.initial_seed())
    image = result.images[0]
    return image, used_seed


# Override handler with fixed version
def handler(job):
    """RunPod handler function."""
    job_input = job["input"]
    start_time = time.time()

    try:
        params = validate_inputs(job_input)
    except ValueError as e:
        return {"error": str(e)}

    try:
        image, used_seed = generate_image_fixed(
            prompt=params["prompt"],
            width=params["width"],
            height=params["height"],
            num_inference_steps=params["num_inference_steps"],
            guidance_scale=params["guidance_scale"],
            seed=params["seed"],
        )

        # Encode image to base64 PNG
        buffer = BytesIO()
        image.save(buffer, format="PNG")
        image_b64 = base64.b64encode(buffer.getvalue()).decode("utf-8")

        inference_time = time.time() - start_time

        return {
            "image": image_b64,
            "seed": used_seed,
            "width": params["width"],
            "height": params["height"],
            "inference_time_seconds": round(inference_time, 2),
        }

    except Exception as e:
        return {"error": f"Generation failed: {str(e)}"}


runpod.serverless.start({"handler": handler})
