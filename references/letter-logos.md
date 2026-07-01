# Letter/Abbreviation Logo Generation — Prompt Patterns

## Problem
Image models (Gemini, GPT Image) systematically fail at rendering legible letters:
- Merge letters into one abstract shape
- Substitute wrong letters (NC → MIC)
- Add excessive blur/glow/soft effects
- Generate illegible decorative letterforms

## Verified Working Prompts

### Minimal clean (white on dark)
```
A square icon with exactly two capital letters 'NC' in a bold sans-serif font.
The letters are solid bright white, sharp edges, no blur, no glow, no soft effects.
The N is on the left, the C is on the right, with clear spacing between them.
Background is a flat solid dark purple-blue color.
Pixel-sharp edges, no gradients on the letters themselves.
Flat design, modern, minimal.
```

### 3D metallic (gold on green)
```
Square app icon. Two large bold capital letters 'NC' rendered in thick 3D blocky style
with sharp hard edges. The letters have a metallic gold surface with bright specular
highlights. They cast strong dark shadows on the background. Background is a rich deep
emerald green, completely flat and solid. No blur, no bokeh, no soft edges — everything
is razor sharp. The letters look like carved metal blocks. Professional product logo
style, no decorations, no particles, no glow — just the sharp 3D NC letters on green.
```

### Neon style (softer but letters still readable)
```
A square icon. Letters 'NC' rendered in a neon light style — the letters are formed by
glowing neon tubes. The N glows in electric cyan-blue, the C glows in hot pink-magenta.
Background is a dark matte surface with subtle reflections of the neon colors below.
The overall aesthetic is cyberpunk-retro, vibrant against the dark background.
No other text besides NC.
```
⚠️ Neon style works but letters may appear semi-transparent/soft. Use only if user explicitly wants neon aesthetic.

## Failed Prompts (avoid these patterns)

### Too vague — letters merged/unreadable
```
❌ "Letters NC with metallic gradient on dark background"
→ Result: abstract merged shape, not two distinct letters
```

### Wrong letters generated
```
❌ "Stylized letters carved from obsidian with magma glow"
→ Result: model hallucinated "MIC" instead of "NC"
```

### Excessive decoration — letters lost
```
❌ "Letters NC with radial burst, particles, geometric pattern"
→ Result: letters barely visible amid decorations
```

## Key Rules
1. Always specify `"exactly N capital letters 'XY'"` — fixes count and identity
2. Always add `"sharp edges, no blur, no glow, no soft effects"` — blocks default softening
3. Always add `"clearly separated"` for multi-letter — prevents merging
4. Keep background simple (solid color or subtle gradient) — busy backgrounds fight with letters
5. ALWAYS verify with vision_analyze that correct letters were rendered
6. If wrong letters → retry with even more explicit prompt: `"the letter N followed by the letter C, two separate distinct characters"`
