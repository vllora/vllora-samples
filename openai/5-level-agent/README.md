# 5-Level Nested Agent

A demonstration of deep agent nesting with a 5-level hierarchy: Research Coordinator → Topic Analyzers → Data Gatherers → Fact Verifiers.

## Setup

1. Copy the environment template and configure your keys:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your API keys:
   ```env
   VLLORA_API_BASE_URL=http://0.0.0.0:9090/v1
   VLLORA_API_KEY=no_key
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Run

```bash
python main.py
```

The agent will prompt you for a research query. Try: "Evolution of computers" or "Space exploration history"

## Learn More

📚 [vLLora Documentation](https://vllora.dev/docs)

