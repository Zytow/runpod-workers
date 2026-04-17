"""LTX I2V Worker for RunPod Serverless."""

import base64
import io
import os
import time
from pathlib import Path

import imageio
import numpy as np
import requests
import runpod
from diffusers import LTXVideoPipeline
from PIL import Image
import torch

# Global model cache
pipeline = None


def load_model():
    """Load and cache the LTX Video model globally."""
    global pipeline
    if pipeline is None:
        model_path = os.environ.get("MODEL_PATH", "/runpod-volume/models/ltx-video-2.3")
        hf_token = os.environ.get("HUGGING_FACE_HUB_TOKEN")

        pipeline = LTXVideoPipeline.from_pretrained(
            model_path,
            token=hf_token,
            torch_dtype=torch.bfloat16,
        )
        pipeline = pipeline.to("cuda")
    return pipeline


def download_image(image_url):
    """Download image from URL."""
    response = requests.get(image_url, timeout=30)
    response.raise_for_status()
    return Image.open(io.BytesIO(response.content)).convert("RGB")


def validate_inputs(input_data):
    """Validate and extract input parameters."""
    image_url = input_data.get("image_url")
    if not image_url:
        raise ValueError("image_url is required")

    prompt = input_data.get("prompt")
    if not prompt:
        raise ValueError("prompt is required")

    negative_prompt = input_data.get(
        "negative_prompt",
        "worst quality, inconsistent motion, blurry, jittery, distorted"
    )

    width = input_data.get("width", 768)
    allowed_sizes = [512, 768, 1024]
    if width not in allowed_sizes:
        raise ValueError(f"width must be one of {allowed_sizes}")

    height = input_data.get("height", 512)
    if height not in allowed_sizes:
        raise ValueError(f"height must be one of {allowed_sizes}")

    num_frames = input_data.get("num_frames", 97)
    allowed_frames = [25, 49, 73, 97]
    if num_frames not in allowed_frames:
        raise ValueError(f"num_frames must be one of {allowed_frames}")

    fps = input_data.get("fps", 24)

    num_inference_steps = input_data.get("num_inference_steps", 4)

    guidance_scale = input_data.get("guidance_scale", 1.0)

    seed = input_data.get("seed")
    if seed is not None:
        seed = int(seed)

    return {
        "image_url": image_url,
        "prompt": prompt,
        "negative_prompt": negative_prompt,
        "width": width,
        "height": height,
        "num_frames": num_frames,
        "fps": fps,
        "num_inference_steps": num_inference_steps,
        "guidance_scale": guidance_scale,
        "seed": seed,
    }


def generate_video(image_url, prompt, negative_prompt, width, height, num_frames, fps, num_inference_steps, guidance_scale, seed):
    """Generate video using LTX Video pipeline."""
    pipe = load_model()

    # Download and prepare input image
    input_image = download_image(image_url)
    input_image = input_image.resize((width, height))

    # Set seed
    if seed is not None:
        generator = torch.Generator(device="cuda").manual_seed(seed)
    else:
        generator = torch.Generator(device="cuda").manual_seed(int(time.time() * 1000) % (2**32))

    used_seed = int(generator.initial_seed())

    # Generate video
    result = pipe(
        image=input_image,
        prompt=prompt,
        negative_prompt=negative_prompt,
        num_frames=num_frames,
        num_inference_steps=num_inference_steps,
        guidance_scale=guidance_scale,
        generator=generator,
        height=height,
        width=width,
    )

    # Extract video frames
    frames = result.frames[0]  # Shape: [T, H, W, C]
    if isinstance(frames, torch.Tensor):
        frames = frames.cpu().numpy()

    # Normalize to uint8 if needed
    if frames.dtype != np.uint8:
        frames = (frames * 255).astype(np.uint8)

    return frames, used_seed


def handler(job):
    """RunPod handler function."""
    job_input = job["input"]
    start_time = time.time()

    try:
        params = validate_inputs(job_input)
    except ValueError as e:
        return {"error": str(e)}

    try:
        frames, used_seed = generate_video(
            image_url=params["image_url"],
            prompt=params["prompt"],
            negative_prompt=params["negative_prompt"],
            width=params["width"],
            height=params["height"],
            num_frames=params["num_frames"],
            fps=params["fps"],
            num_inference_steps=params["num_inference_steps"],
            guidance_scale=params["guidance_scale"],
            seed=params["seed"],
        )

        # Save video to buffer
        output_buffer = io.BytesIO()
        writer = imageio.get_writer(output_buffer, format="mp4", fps=params["fps"], codec='libx264')

        for frame in frames:
            writer.append_data(frame)
        writer.close()

        video_b64 = base64.b64encode(output_buffer.getvalue()).decode("utf-8")

        inference_time = time.time() - start_time
        duration = len(frames) / params["fps"]

        return {
            "video": video_b64,
            "seed": used_seed,
            "width": params["width"],
            "height": params["height"],
            "num_frames": params["num_frames"],
            "fps": params["fps"],
            "duration_seconds": round(duration, 2),
            "inference_time_seconds": round(inference_time, 2),
        }

    except Exception as e:
        return {"error": f"Generation failed: {str(e)}"}


runpod.serverless.start({"handler": handler})
