# vLLora Samples

Welcome to the **vLLora Samples** repository! This collection showcases practical examples of using vLLora for AI agent observability and tracing. These samples demonstrate various agent frameworks and patterns, all instrumented with vLLora for complete visibility into your agent's behavior.

## What is vLLora?

vLLora is an open-source observability and tracing platform for AI agents. It automatically captures and visualizes agent execution flows, tool calls, and multi-level orchestrations, making it easy to debug, optimize, and understand your AI agents.

🔗 [GitHub Repository](https://github.com/vllora/vllora) | 📦 [PyPI Package](https://pypi.org/project/vllora/)

## Documentation

📚 [View Full Documentation](https://vllora.dev/docs)

## Available Samples

| Sample | Description | Framework |
|--------|-------------|-----------|
| [5-Level Agent](./openai/5-level-agent/) | Multi-level nested agent hierarchy with Research Coordinator → Topic Analyzers → Data Gatherers → Fact Verifiers | OpenAI Agents SDK |
| [Weather Agent](./adk/weather_agent/) | Simple weather and time agent with tool calling | Google ADK |

## Quick Start

### Prerequisites

- Python 3.10+
- vLLora Python Package (see [installation guide](https://vllora.dev/docs/))

### Installation

Install the vLLora Python package for your framework:

```bash
pip install 'vllora[adk]'       # For Google ADK
pip install 'vllora[openai]'    # For OpenAI Agents SDK
```

### Quick Start

Import and initialize once at the start of your script, before creating or running any agents:

```python
from vllora.<framework> import init

init()
```

### Common Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd vllora-samples
   ```

3. **Configure vLLora**
   
   Each sample includes a `.env.example` file. Copy it to `.env` and configure:
   
   ```bash
   cd <sample-directory>
   cp .env.example .env
   ```
   
   Edit the `.env` file with your configuration:
   ```env
   # vLLora Configuration
   VLLORA_API_BASE_URL=http://0.0.0.0:9090/v1
   VLLORA_API_KEY=no_key
   # VLLORA_PROJECT_ID='xxx'  # Optional: specify a project ID
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the sample**
   
   Follow the instructions in each sample's README for specific run commands.

## Viewing Traces

Once you run a sample, vLLora automatically captures all agent interactions. The traces include:

- Agent-to-agent handoffs
- Tool/function calls
- Multi-level orchestrations
- Timing and performance metrics

![vLLora Trace Visualization](./assets/openai-5-level-agent.png)
*Example: 5-level agent orchestration trace showing nested agent calls*

![Agent Execution Details](./assets/adk-weather-agent.png)
*Detailed view of agent execution with tool calls and responses*

## Sample Highlights

### 5-Level Nested Agent (OpenAI)

Demonstrates deep agent nesting with a single `Runner.run()` call, showcasing how vLLora captures complex multi-level orchestrations.

### Weather Agent (Google ADK)

A minimal example of tool usage with ADK agents, perfect for understanding basic agent instrumentation.

## Contributing

These samples are showcased on [vllora.dev](https://vllora.dev) and in blog posts. Contributions are welcome! If you have an interesting agent pattern or use case, please open an issue or pull request.

## Learn More

- 🌐 [vllora.dev](https://vllora.dev)
- 📖 [Documentation](https://vllora.dev/docs)
- 💬 [Join our community](https://join.slack.com/t/vllora/shared_invite/zt-3k4w6s01y-az90w5kwA3_YQWqwOzJuCQ)

