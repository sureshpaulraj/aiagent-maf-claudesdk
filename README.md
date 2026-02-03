# Multi-Agent Workflow with Microsoft Agent Framework and Claude SDK

This example demonstrates a multi-agent workflow using:
- **Microsoft Agent Framework** for orchestrating agents
- **Azure OpenAI (GPT-4)** as a Writer agent
- **Claude Agent SDK via Databricks** as a Reviewer agent

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    Sequential Workflow                          │
│                                                                 │
│  ┌──────────────────┐         ┌──────────────────────────────┐ │
│  │   Writer Agent   │  ───►   │      Reviewer Agent          │ │
│  │  (Azure OpenAI)  │         │ (Claude SDK via Databricks)  │ │
│  │     GPT-4        │         │    Claude Opus 4.5           │ │
│  └──────────────────┘         └──────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

## Prerequisites

- Python 3.11+
- Azure CLI (logged in with `az login`)
- Azure OpenAI resource with a deployed model
- Databricks workspace with Claude models enabled

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/sureshpaulraj/aiagent-maf-claudesdk.git
cd aiagent-maf-claudesdk
```

### 2. Create virtual environment

```bash
python -m venv venv

# Windows
.\venv\Scripts\Activate.ps1

# Linux/macOS
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example environment file and update with your values:

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

| Variable | Description |
|----------|-------------|
| `AZURE_OPENAI_ENDPOINT` | Your Azure OpenAI endpoint URL |
| `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` | Your deployed model name (e.g., `gpt-4o`) |
| `DATABRICKS_HOST` | Your Databricks workspace URL |
| `DATABRICKS_TOKEN` | Databricks Personal Access Token |
| `DATABRICKS_CLAUDE_MODEL` | Claude model name (e.g., `databricks-claude-opus-4-5`) |

### 5. Login to Azure

```bash
az login
```

## Usage

Run the multi-agent workflow:

```bash
python aiagent-maf-claudesdk-multiagent-example.py
```

### Example Output

```
Using Azure OpenAI Endpoint: https://your-resource.openai.azure.com
Using Databricks Claude Endpoint: https://your-workspace.azuredatabricks.net/serving-endpoints/anthropic
Claude Model: databricks-claude-opus-4-5

--- Running Multi-Agent Workflow ---
Writer: Azure OpenAI (GPT-4)
Reviewer: Claude Agent SDK via Databricks Claude Opus 4.5

[user]: Write a tagline for a budget-friendly electric bike.

[writer]: Electrify your ride, not your wallet.

[assistant]: This is a solid tagline! Here's my brief feedback:
**Strengths:**
- Great use of parallelism with "Electrify your ride, not your wallet"
- Clever wordplay connecting "electric" to the product while contrasting it with cost
...
```

## How It Works

### Claude Agent SDK with Databricks

The code automatically configures the Claude Agent SDK to use Databricks by setting these environment variables:

| Variable | Auto-configured Value |
|----------|----------------------|
| `ANTHROPIC_MODEL` | `<DATABRICKS_CLAUDE_MODEL>` |
| `ANTHROPIC_BASE_URL` | `<DATABRICKS_HOST>/serving-endpoints/anthropic` |
| `ANTHROPIC_AUTH_TOKEN` | `<DATABRICKS_TOKEN>` |
| `ANTHROPIC_CUSTOM_HEADERS` | `x-databricks-use-coding-agent-mode: true` |

This allows the Claude Agent SDK to communicate with Databricks' native Anthropic-compatible endpoint.

### Available Databricks Claude Models

- `databricks-claude-opus-4-5` - Most capable, best for complex tasks
- `databricks-claude-sonnet-4-5` - Balanced performance and cost
- `databricks-claude-haiku-4-5` - Fastest, most cost-effective

## Project Structure

```
├── aiagent-maf-claudesdk-multiagent-example.py  # Main workflow script
├── requirements.txt                              # Python dependencies
├── .env.example                                  # Environment variables template
├── .env                                          # Your configuration (git-ignored)
├── venv/                                         # Virtual environment (git-ignored)
└── README.md                                     # This file
```

## References

- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework)
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python)
- [Build AI Agents with Claude Agent SDK and Microsoft Agent Framework](https://devblogs.microsoft.com/semantic-kernel/build-ai-agents-with-claude-agent-sdk-and-microsoft-agent-framework/)
- [Databricks Foundation Model APIs](https://learn.microsoft.com/en-us/azure/databricks/machine-learning/foundation-model-apis/)

## License

MIT
