# nano-banana-pro

Генератор и редактор изображений через [OpenRouter](https://openrouter.ai). Поддерживает Gemini (Nano Banana) и GPT Image модели. Один скрипт, один API-ключ, все модели.

## Модели

| Модель | ID | ~Цена/изо | Форматы |
|--------|-----|----------|---------|
| **Flash Lite** | `google/gemini-3.1-flash-lite-image` | $0.04 | Любой |
| **Nano Banana 2** | `google/gemini-3.1-flash-image-preview` | $0.07 | Любой |
| **Nano Banana Pro** | `google/gemini-3-pro-image-preview` | $0.07 | Любой |
| GPT-5 Image Mini | `openai/gpt-5-image-mini` | $0.04-0.08 | 1:1 только |
| GPT-5 Image | `openai/gpt-5-image` | $0.10-0.17 | 1:1 только |
| GPT-5.4 Image 2 | `openai/gpt-5.4-image-2` | $0.08-0.12 | 1:1 только |

> GPT Image через OpenRouter ограничен 1024×1024. Для нестандартных форматов используйте Gemini модели.

## Быстрый старт

```bash
export OPENROUTER_API_KEY="sk-or-v1-..."

# Генерация (по умолчанию Nano Banana 2, 16:9)
uv run scripts/generate_image.py \
  --prompt "A cute robot in pixel art style" \
  --filename output.png \
  --aspect-ratio 1:1

# Дешёвый черновик через Flash Lite
uv run scripts/generate_image.py \
  --prompt "Abstract geometric art" \
  --filename art.png \
  --model "google/gemini-3.1-flash-lite-image" \
  --aspect-ratio 16:9 \
  --resolution 2K

# Редактирование существующего изображения
uv run scripts/generate_image.py \
  --prompt "Remove the background, make it white" \
  --filename edited.png \
  --input-image photo.jpg
```

## Параметры

| Параметр | По умолчанию | Описание |
|----------|-------------|----------|
| `--prompt`, `-p` | *(обязательный)* | Описание изображения |
| `--filename`, `-f` | *(обязательный)* | Путь к выходному файлу |
| `--model`, `-m` | `google/gemini-3.1-flash-image-preview` | ID модели |
| `--resolution`, `-r` | `1K` | Разрешение: `1K`, `2K`, `4K` |
| `--aspect-ratio`, `-a` | `16:9` | Соотношение сторон: `1:1`, `16:9`, `9:16`, `4:3`, `3:4` |
| `--input-image`, `-i` | — | Входное изображение для редактирования |
| `--api-key`, `-k` | `$OPENROUTER_API_KEY` | Ключ OpenRouter |

## Требования

- Python ≥ 3.10
- [uv](https://github.com/astral-sh/uv) (для запуска скрипта)
- OpenRouter API ключ ([получить](https://openrouter.ai/keys))

## Как это работает

Скрипт отправляет запрос к OpenRouter API (`/v1/chat/completions`) с `modalities: ["image", "text"]` и `image_config` параметрами. Ответ приходит как base64 data URL в поле `images[0].image_url.url`.

Для Gemini моделей: любой aspect ratio + разрешение 1K/2K/4K + редактирование через входное изображение.
Для GPT Image: только 1024×1024 через OpenRouter (ограничение OpenRouter, не OpenAI).

## Структура

```
nano-banana-pro/
├── SKILL.md                      # Hermes Agent skill file
├── README.md
├── scripts/
│   └── generate_image.py         # Main script (stdlib only, zero deps)
└── references/
    ├── letter-logos.md           # Text/logo generation tips
    ├── openai-image-sizes.md     # OpenAI size reference
    └── pricing-comparison.md     # Pricing details
```

## Лицензия

MIT
