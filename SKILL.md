---
name: nano-banana-pro
description: "Генератор и редактор изображений через OpenRouter: Gemini (Nano Banana) и GPT Image (OpenAI). Генерация с нуля и редактирование по референсу."
version: 4.0
---

# Nano Banana Pro + GPT Image

Генерация и редактирование изображений через OpenRouter API. Все модели используют одинаковый API-формат (chat completions, `images` массив в ответе) и один ключ OpenRouter.

## Модели

| Модель | ID | Цена/изо (1K) | Когда использовать |
|--------|-----|--------------|-------------------|
| Flash Lite | `google/gemini-3.1-flash-lite-image` | **~$0.04** | Самая дешёвая, быстрая, черновики |
| Nano Banana 2 | `google/gemini-3.1-flash-image-preview` | **~$0.07** | Быстро и дёшево, **любой формат** (1:1, 9:16, 16:9...) |
| Nano Banana Pro | `google/gemini-3-pro-image-preview` | **~$0.07** | Улучшенное качество, **любой формат** |
| GPT-5 Image Mini | `openai/gpt-5-image-mini` | ~$0.04-0.08 | Лучше детали, но **через OpenRouter только 1:1** ⚠️ |
| GPT-5 Image | `openai/gpt-5-image` | ~$0.10-0.17 | Макс. качество, **через OpenRouter только 1:1** ⚠️ |
| GPT-5.4 Image 2 | `openai/gpt-5.4-image-2` | ~$0.08-0.12 | Топовый, **через OpenRouter только 1:1** ⚠️ |

**Правило:** если нужен НЕ квадрат (9:16 сторис, 16:9 баннер, 4:3 пост) → используй Gemini модели с `image_config.aspect_ratio`. GPT Image через OpenRouter — только для 1:1.

## Когда использовать

- Генерация изображений с нуля по описанию
- Редактирование существующих изображений (удаление фона, смена стиля, добавление элементов)
- Когда ComfyUI не установлен или не нужен

## Команды

### Генерация с нуля (по умолчанию — Nano Banana 2)
```bash
uv run scripts/generate_image.py --prompt "description" --filename "output.png" \
  [--model MODEL_ID] [--resolution 1K|2K|4K] [--aspect-ratio 1:1]
```

### Редактирование (по референсу)
```bash
uv run scripts/generate_image.py --prompt "what to change" --filename "output.png" \
  --input-image "path/to/input.png" [--resolution 2K]
```

### Примеры

```bash
# Дешёвый черновик через Flash Lite
uv run scripts/generate_image.py \
  --prompt "A cute robot in pixel art style" \
  --filename robot.png \
  --model "google/gemini-3.1-flash-lite-image" \
  --aspect-ratio 1:1

# Высокое качество через Nano Banana Pro
uv run scripts/generate_image.py \
  --prompt "Professional product photo of a golden watch on marble" \
  --filename watch.png \
  --model "google/gemini-3-pro-image-preview" \
  --resolution 2K \
  --aspect-ratio 4:3

# Редактирование
uv run scripts/generate_image.py \
  --prompt "Remove the background, make it pure white" \
  --filename clean.png \
  --input-image original.jpg
```

### Генерация через GPT Image (прямой вызов через Python)
Для GPT Image — вызывай API напрямую (скрипт заточен под Gemini):
```python
import json, urllib.request, base64, os

api_key = os.environ.get("OPENROUTER_API_KEY")
data = {
    'model': 'openai/gpt-5-image-mini',
    'messages': [{'role': 'user', 'content': 'prompt here'}],
    'modalities': ['image', 'text'],
}
req = urllib.request.Request(
    'https://openrouter.ai/api/v1/chat/completions',
    data=json.dumps(data).encode(),
    headers={'Authorization': f'Bearer {api_key}', 'Content-Type': 'application/json'},
    method='POST',
)
with urllib.request.urlopen(req, timeout=180) as r:
    result = json.loads(r.read().decode())
    msg = result['choices'][0]['message']
    url = msg['images'][0]['image_url']['url']
    b64 = url.split(',', 1)[1]
    with open('output.png', 'wb') as f:
        f.write(base64.b64decode(b64))
```

## Параметры (для скрипта generate_image.py)

| Параметр | По умолчанию | Описание |
|----------|-------------|----------|
| `--prompt`, `-p` | *(обязательный)* | Описание изображения |
| `--filename`, `-f` | *(обязательный)* | Путь к выходному файлу |
| `--model`, `-m` | `google/gemini-3.1-flash-image-preview` | ID модели |
| `--resolution`, `-r` | `1K` | Разрешение: `1K`, `2K`, `4K` |
| `--aspect-ratio`, `-a` | `16:9` | Соотношение: `1:1`, `16:9`, `9:16`, `4:3`, `3:4` |
| `--input-image`, `-i` | — | Входное изображение для редактирования |
| `--api-key`, `-k` | `$OPENROUTER_API_KEY` | Ключ OpenRouter |

## API ключ

Скрипт ищет ключ в порядке приоритета:
1. Параметр `--api-key`
2. Переменная окружения `OPENROUTER_API_KEY`

## Pitfalls

### Буквы и аббревиатуры — высокий риск кривой генерации
Модели систематически портят буквы:
- **Сливают буквы** в одну абстрактную форму
- **Подменяют буквы** (NC → MIC)
- **Добавляют размытие** — blur, glow, soft edges

**Рабочий паттерн:**
```
Exactly two capital letters 'XY' in a bold sans-serif font.
Sharp edges, no blur, no glow, no soft effects.
Clearly separated and distinctly readable.
```

Всегда проверяй результат через vision — модели часто рисуют неправильные буквы.

### Уточняй формат (aspect ratio) ПЕРЕД генерацией
Не гадай — спроси. «Баннер» → 1:1, 9:16, 16:9?

### Промпт на английском для лучшего текста на изображениях
Модель лучше генерирует читаемый текст при англоязычном промпте. Русский текст вставляй в кавычках: `'...text "НЕЙРОХОСТ"...tagline: "Твой AI-агент 24/7"...'`

### Итеративная генерация: редактируй, а не перегенерируй
При изменении деталей используй `--input-image` вместо генерации с нуля.

### Сложные абстрактные промпты дают мусор
Начинай с простого: называй объекты напрямую ("white speech bubble", "dark navy background").

### Реальные цены OpenRouter
OpenRouter списывает **~$0.07** за Gemini (фиксировано), Flash Lite **~$0.04**. GPT Image — token-based, варьируется.

## Ссылки

- Скрипт: `scripts/generate_image.py`
- Справочник размеров OpenAI: `references/openai-image-sizes.md`
- Буквы/аббревиатуры в логотипах: `references/letter-logos.md`
- Цены (OpenRouter): `references/pricing-comparison.md`
- API: `https://openrouter.ai/api/v1/chat/completions` (все модели, один формат)
