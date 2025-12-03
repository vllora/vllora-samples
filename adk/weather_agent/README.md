# Weather Agent (Google ADK)

A simple weather and time agent using Google ADK with tool calling capabilities.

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

From the adk root folder, run:

```bash
adk run weather_agent 
```

The agent can answer questions about weather and time in New York.

## Learn More

📚 [vLLora Documentation](https://vllora.dev/docs)

