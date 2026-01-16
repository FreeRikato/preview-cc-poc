# preview-poc

## Prerequisites
- Python 3.10+
- uv
- Node.js 18+ (for `@anthropic-ai/claude-code`)

## Install dependencies
```bash
uv sync
```

## Configure GLM 4.7 proxy
Create a `.env` file with your Z.AI API key:

```env
# .env file
# Get your key from https://z.ai/manage-apikey/apikey-list
ANTHROPIC_AUTH_TOKEN=your_zai_api_key_here

# Point to the GLM Proxy
ANTHROPIC_BASE_URL=https://api.z.ai/api/anthropic

# Map the default models to GLM 4.7 as per the documentation
ANTHROPIC_DEFAULT_SONNET_MODEL=glm-4.7
ANTHROPIC_DEFAULT_OPUS_MODEL=glm-4.7
ANTHROPIC_DEFAULT_HAIKU_MODEL=glm-4.5-air
```

## Install Claude Code CLI
```bash
npm install -g @anthropic-ai/claude-code
```

## Run
```bash
uv run python main.py "What is 2+2?"
```
