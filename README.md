# RunPod AI Workers Monorepo

Two RunPod Serverless Workers for AI-powered image and video generation.

## Workers

### FLUX Klein Worker (`flux-klein-worker/`)
Image generation using FLUX Schnell model.

**Input Parameters:**
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| prompt | string | required | Text prompt for generation |
| width | int | 1024 | Image width (512, 768, 1024, 1280, 1536) |
| height | int | 1024 | Image height (512, 768, 1024, 1280, 1536) |
| num_inference_steps | int | 4 | Steps (1-8) |
| guidance_scale | float | 0.0 | Guidance scale |
| seed | int | random | Random seed |

**Output:**
```json
{
  "image": "base64_encoded_png",
  "seed": 12345,
  "width": 1024,
  "height": 1024,
  "inference_time_seconds": 2.34
}
```

### LTX I2V Worker (`ltx-i2v-worker/`)
Image-to-Video generation using LTX Video 2.3.

**Input Parameters:**
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| image_url | string | required | URL of input image |
| prompt | string | required | Video description |
| negative_prompt | string | "worst quality..." | Negative prompt |
| width | int | 768 | Video width (512, 768, 1024) |
| height | int | 512 | Video height (512, 768, 1024) |
| num_frames | int | 97 | Frames (25, 49, 73, 97) |
| fps | int | 24 | Frames per second |
| num_inference_steps | int | 4 | Steps |
| guidance_scale | float | 1.0 | Guidance scale |
| seed | int | random | Random seed |

**Output:**
```json
{
  "video": "base64_encoded_mp4",
  "seed": 12345,
  "width": 768,
  "height": 512,
  "num_frames": 97,
  "fps": 24,
  "duration_seconds": 4.04,
  "inference_time_seconds": 45.67
}
```

## Deployment

### GitHub Actions

Pushes to `main` automatically build and push Docker images:

- `flux-klein-worker/` → `ghcr.io/zytow/flux-klein-worker`
- `ltx-i2v-worker/` → `ghcr.io/zytow/ltx-i2v-worker`

### Manual Docker Build

```bash
# FLUX Worker
docker build -t ghcr.io/zytow/flux-klein-worker:latest flux-klein-worker/
docker push ghcr.io/zytow/flux-klein-worker:latest

# LTX Worker
docker build -t ghcr.io/zytow/ltx-i2v-worker:latest ltx-i2v-worker/
docker push ghcr.io/zytow/ltx-i2v-worker:latest
```

## API Usage

### RunPod Endpoints

```python
import runpod

runpod.api_key = "YOUR_API_KEY"

# FLUX Image Generation
endpoint = runpod.Endpoint("YOUR_FLUX_ENDPOINT_ID")
result = endpoint.run_sync({
    "prompt": "A beautiful landscape",
    "width": 1024,
    "height": 768,
    "num_inference_steps": 4,
    "seed": 42
})

# LTX Video Generation
endpoint = runpod.Endpoint("YOUR_LTX_ENDPOINT_ID")
result = endpoint.run_sync({
    "image_url": "https://example.com/input.jpg",
    "prompt": "The camera slowly pans across the scene",
    "num_frames": 97,
    "fps": 24
})
```

## MCP Server (Claude Desktop)

Install dependencies:
```bash
cd mcp-server
pip install -r requirements.txt
```

Configure `mcp-server/.env`:
```env
RUNPOD_API_KEY=your_api_key
FLUX_ENDPOINT_ID=your_flux_endpoint_id
LTX_ENDPOINT_ID=your_ltx_endpoint_id
```

Add to Claude Desktop config (`~/Library/Application Support/Claude/claude_desktop_config.json`):
```json
{
  "mcpServers": {
    "runpod-workers": {
      "command": "python",
      "args": ["/path/to/mcp-server/server.py"],
      "env": {
        "RUNPOD_API_KEY": "your_api_key",
        "FLUX_ENDPOINT_ID": "your_flux_endpoint_id",
        "LTX_ENDPOINT_ID": "your_ltx_endpoint_id"
      }
    }
  }
}
```

### MCP Tools

- `generate_image(prompt, width, height, num_inference_steps, guidance_scale, seed)`
- `generate_video(image_url, prompt, width, height, num_frames, fps, num_inference_steps, guidance_scale, seed)`

## Local Testing

```bash
# FLUX Worker
cd flux-klein-worker
python -c "
from handler import handler
result = handler({'input': {'prompt': 'test', 'width': 512, 'height': 512}})
print(result)
"

# LTX Worker
cd ltx-i2v-worker
python -c "
from handler import handler
result = handler({'input': {'image_url': 'https://example.com/img.jpg', 'prompt': 'test video'}})
print(result)
"
```

## Requirements

- RunPod account with API key
- Network Volume: `5w1vd64gia`
- HuggingFace token for gated models
- Docker (for local builds)
