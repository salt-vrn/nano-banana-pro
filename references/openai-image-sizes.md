# OpenAI GPT Image — Native Size Support

Source: https://developers.openai.com/api/docs/guides/image-generation (May 2026)

## Popular Sizes (gpt-image-2)
- `1024x1024` — square
- `1536x1024` — landscape
- `1024x1536` — portrait
- `2048x2048` — 2K square
- `2048x1152` — 2K landscape
- `3840x2160` — 4K landscape
- `2160x3840` — 4K portrait
- `auto` — default (model chooses)

## Constraints
- Max edge: 3840px
- Both edges must be multiples of 16px
- Long:short ratio ≤ 3:1
- Total pixels: 655,360 – 8,294,400

## Quality Options
- `low` — fast drafts, thumbnails
- `medium` — balanced
- `high` — final assets
- `auto` — default

## Output Formats
- `png` (default), `jpeg`, `webp`
- `output_compression` (0-100) for jpeg/webp

## Legacy Models (gpt-image-1, gpt-image-1-mini)
- Only 3 sizes: 1024x1024, 1024x1536, 1536x1024

## OpenRouter Limitation (May 2026)
OpenRouter chat completions endpoint does NOT pass `size` parameter to GPT Image models.
Always returns 1024x1024 regardless of what you send.
Workaround: use `openrouter:image_generation` server tool (beta, unreliable).
For non-square images: use Gemini models with `image_config.aspect_ratio`.
