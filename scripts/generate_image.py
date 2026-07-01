#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""
Generate and edit images via OpenRouter API (Gemini & GPT Image models).

Usage:
    uv run generate_image.py --prompt "description" --filename "output.png" [--model MODEL] [--resolution 1K|2K|4K] [--aspect-ratio 16:9] [--input-image ref.png] [--api-key KEY]

Models (Gemini — any aspect ratio):
    google/gemini-3.1-flash-lite-image       ~$0.04/1K  cheapest, fast
    google/gemini-3.1-flash-image-preview    ~$0.07/1K  default
    google/gemini-3-pro-image-preview        ~$0.07/1K  best quality

Models (GPT — 1:1 only via OpenRouter):
    openai/gpt-5-image-mini                  ~$0.04-0.08/1K
    openai/gpt-5-image                       ~$0.10-0.17/1K
    openai/gpt-5.4-image-2                   ~$0.08-0.12/1K
"""

import argparse
import base64
import os
import sys
import json
import mimetypes
from pathlib import Path
import urllib.request


DEFAULT_MODEL = "google/gemini-3.1-flash-image-preview"


def get_api_key(provided_key: str | None) -> str | None:
    """Find OpenRouter API key from args or environment."""
    if provided_key:
        return provided_key
    return os.environ.get("OPENROUTER_API_KEY")


def image_to_data_url(image_path: str) -> str:
    """Convert a local image file to a data URL for inline editing."""
    mime_type, _ = mimetypes.guess_type(image_path)
    if not mime_type:
        mime_type = "image/jpeg"
    with open(image_path, "rb") as img_f:
        b64_img = base64.b64encode(img_f.read()).decode("utf-8")
    return f"data:{mime_type};base64,{b64_img}"


def main():
    parser = argparse.ArgumentParser(
        description="Generate/edit images via OpenRouter API"
    )
    parser.add_argument("--prompt", "-p", required=True, help="Image description/prompt")
    parser.add_argument("--filename", "-f", required=True, help="Output filename")
    parser.add_argument("--input-image", "-i", help="Input image path for editing")
    parser.add_argument(
        "--model", "-m", default=DEFAULT_MODEL,
        help=f"Model ID (default: {DEFAULT_MODEL})"
    )
    parser.add_argument(
        "--resolution", "-r", choices=["1K", "2K", "4K"], default="1K",
        help="Output resolution: 1K (default), 2K, or 4K"
    )
    parser.add_argument("--api-key", "-k", help="OpenRouter API key")
    parser.add_argument(
        "--aspect-ratio", "-a", default="16:9",
        help="Aspect ratio: 16:9 (default), 9:16, 4:3, 3:4, 1:1"
    )

    args = parser.parse_args()

    api_key = get_api_key(args.api_key)
    if not api_key:
        print("Error: No API key provided.", file=sys.stderr)
        print("Set OPENROUTER_API_KEY env var or pass --api-key", file=sys.stderr)
        sys.exit(1)

    output_path = Path(args.filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Build message content
    content = [{"type": "text", "text": args.prompt}]

    if args.input_image:
        try:
            data_url = image_to_data_url(args.input_image)
            content.append({"type": "image_url", "image_url": {"url": data_url}})
            print(f"Loaded input image: {args.input_image}")
        except Exception as e:
            print(f"Error loading input image: {e}", file=sys.stderr)
            sys.exit(1)

    print(f"{'Editing' if args.input_image else 'Generating'} image...")
    print(f"Model: {args.model} | Resolution: {args.resolution} | Aspect: {args.aspect_ratio}")

    data = {
        "model": args.model,
        "messages": [{"role": "user", "content": content}],
        "modalities": ["image", "text"],
        "image_config": {
            "aspect_ratio": args.aspect_ratio,
            "image_size": args.resolution
        }
    }

    try:
        req = urllib.request.Request(
            "https://openrouter.ai/api/v1/chat/completions",
            data=json.dumps(data).encode(),
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )

        with urllib.request.urlopen(req, timeout=180) as r:
            result = json.loads(r.read().decode())
            message = result["choices"][0].get("message", {})

            if message.get("images"):
                image_url = message["images"][0].get("image_url", {}).get("url", "")
                if image_url.startswith("data:image"):
                    b64_data = image_url.split(",", 1)[1]
                    image_data = base64.b64decode(b64_data)
                    with open(output_path, "wb") as f:
                        f.write(image_data)
                    print(f"\nImage saved: {output_path.resolve()} ({len(image_data)} bytes)")
                    sys.exit(0)

            raise ValueError(f"No image in response: {message.keys()}")

    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"HTTP {e.code}: {body[:500]}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error generating image: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
