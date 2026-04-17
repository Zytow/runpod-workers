"""MCP Server for RunPod FLUX Klein and LTX I2V Endpoints."""

import os
import time
from typing import Any

import httpx
from dotenv import load_dotenv
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

load_dotenv()

# Configuration
RUNPOD_API_KEY = os.getenv("RUNPOD_API_KEY", "")
FLUX_ENDPOINT_ID = os.getenv("FLUX_ENDPOINT_ID", "")
LTX_ENDPOINT_ID = os.getenv("LTX_ENDPOINT_ID", "")

# Server setup
server = Server("runpod-workers")


@server.list_tools()
async def list_tools() -> list[Tool]:
    """List available tools."""
    return [
        Tool(
            name="generate_image",
            description="Generate an image using FLUX Klein model on RunPod Serverless",
            inputSchema={
                "type": "object",
                "properties": {
                    "prompt": {
                        "type": "string",
                        "description": "Text prompt for image generation",
                    },
                    "width": {
                        "type": "integer",
                        "description": "Image width (512, 768, 1024, 1280, or 1536)",
                        "default": 1024,
                    },
                    "height": {
                        "type": "integer",
                        "description": "Image height (512, 768, 1024, 1280, or 1536)",
                        "default": 1024,
                    },
                    "num_inference_steps": {
                        "type": "integer",
                        "description": "Number of inference steps (1-8)",
                        "default": 4,
                    },
                    "guidance_scale": {
                        "type": "number",
                        "description": "Guidance scale (0.0 for FLUX Schnell)",
                        "default": 0.0,
                    },
                    "seed": {
                        "type": "integer",
                        "description": "Random seed for reproducibility (optional)",
                    },
                },
                "required": ["prompt"],
            },
        ),
        Tool(
            name="generate_video",
            description="Generate a video using LTX Video I2V model on RunPod Serverless",
            inputSchema={
                "type": "object",
                "properties": {
                    "image_url": {
                        "type": "string",
                        "description": "URL of the input image for video generation",
                    },
                    "prompt": {
                        "type": "string",
                        "description": "Text prompt describing the video",
                    },
                    "negative_prompt": {
                        "type": "string",
                        "description": "Negative prompt to avoid certain elements",
                        "default": "worst quality, inconsistent motion, blurry, jittery, distorted",
                    },
                    "width": {
                        "type": "integer",
                        "description": "Video width (512, 768, or 1024)",
                        "default": 768,
                    },
                    "height": {
                        "type": "integer",
                        "description": "Video height (512, 768, or 1024)",
                        "default": 512,
                    },
                    "num_frames": {
                        "type": "integer",
                        "description": "Number of frames (25, 49, 73, or 97)",
                        "default": 97,
                    },
                    "fps": {
                        "type": "integer",
                        "description": "Frames per second",
                        "default": 24,
                    },
                    "num_inference_steps": {
                        "type": "integer",
                        "description": "Number of inference steps",
                        "default": 4,
                    },
                    "guidance_scale": {
                        "type": "number",
                        "description": "Guidance scale",
                        "default": 1.0,
                    },
                    "seed": {
                        "type": "integer",
                        "description": "Random seed for reproducibility (optional)",
                    },
                },
                "required": ["image_url", "prompt"],
            },
        ),
    ]


def poll_job_status(endpoint_id: str, job_id: str, timeout: int = 300) -> dict[str, Any]:
    """Poll job status until completion."""
    start_time = time.time()
    poll_interval = 2

    headers = {
        "Authorization": f"Bearer {RUNPOD_API_KEY}",
        "Content-Type": "application/json",
    }

    while time.time() - start_time < timeout:
        response = httpx.get(
            f"https://api.runpod.ai/v2/{endpoint_id}/status/{job_id}",
            headers=headers,
            timeout=30,
        )
        response.raise_for_status()
        data = response.json()

        status = data.get("status")
        if status == "COMPLETED":
            return data
        elif status in ["FAILED", "CANCELLED"]:
            raise RuntimeError(f"Job {status}: {data.get('output', {}).get('error', 'Unknown error')}")

        time.sleep(poll_interval)

    raise TimeoutError(f"Job polling timed out after {timeout} seconds")


async def call_runpod_endpoint(endpoint_id: str, input_data: dict[str, Any]) -> dict[str, Any]:
    """Call RunPod endpoint and wait for result."""
    headers = {
        "Authorization": f"Bearer {RUNPOD_API_KEY}",
        "Content-Type": "application/json",
    }

    response = httpx.post(
        f"https://api.runpod.ai/v2/{endpoint_id}/runsync",
        headers=headers,
        json={"input": input_data},
        timeout=320,
    )
    response.raise_for_status()
    return response.json()


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
    """Handle tool calls."""
    if name == "generate_image":
        input_data = {
            "prompt": arguments["prompt"],
            "width": arguments.get("width", 1024),
            "height": arguments.get("height", 1024),
            "num_inference_steps": arguments.get("num_inference_steps", 4),
            "guidance_scale": arguments.get("guidance_scale", 0.0),
        }
        if "seed" in arguments and arguments["seed"] is not None:
            input_data["seed"] = arguments["seed"]

        result = await call_runpod_endpoint(FLUX_ENDPOINT_ID, input_data)

        if result.get("status") == "COMPLETED":
            output = result.get("output", {})
            return [TextContent(
                type="text",
                text=f"Image generated successfully!\n"
                     f"- Seed: {output.get('seed')}\n"
                     f"- Size: {output.get('width')}x{output.get('height')}\n"
                     f"- Inference time: {output.get('inference_time_seconds')}s\n"
                     f"- Image data: {output.get('image', '')[:100]}...",
            )]
        else:
            return [TextContent(type="text", text=f"Error: {result.get('output', {}).get('error', 'Unknown error')}")]

    elif name == "generate_video":
        input_data = {
            "image_url": arguments["image_url"],
            "prompt": arguments["prompt"],
            "negative_prompt": arguments.get("negative_prompt", "worst quality, inconsistent motion, blurry, jittery, distorted"),
            "width": arguments.get("width", 768),
            "height": arguments.get("height", 512),
            "num_frames": arguments.get("num_frames", 97),
            "fps": arguments.get("fps", 24),
            "num_inference_steps": arguments.get("num_inference_steps", 4),
            "guidance_scale": arguments.get("guidance_scale", 1.0),
        }
        if "seed" in arguments and arguments["seed"] is not None:
            input_data["seed"] = arguments["seed"]

        result = await call_runpod_endpoint(LTX_ENDPOINT_ID, input_data)

        if result.get("status") == "COMPLETED":
            output = result.get("output", {})
            return [TextContent(
                type="text",
                text=f"Video generated successfully!\n"
                     f"- Seed: {output.get('seed')}\n"
                     f"- Size: {output.get('width')}x{output.get('height')}\n"
                     f"- Duration: {output.get('duration_seconds')}s ({output.get('num_frames')} frames @ {output.get('fps')} fps)\n"
                     f"- Inference time: {output.get('inference_time_seconds')}s\n"
                     f"- Video data: {output.get('video', '')[:100]}...",
            )]
        else:
            return [TextContent(type="text", text=f"Error: {result.get('output', {}).get('error', 'Unknown error')}")]

    else:
        raise ValueError(f"Unknown tool: {name}")


async def main():
    """Main entry point."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
