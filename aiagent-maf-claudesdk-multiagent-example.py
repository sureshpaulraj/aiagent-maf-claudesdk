import asyncio
import os
import warnings
from typing import cast

from dotenv import load_dotenv
from agent_framework import ChatMessage, Role, SequentialBuilder, WorkflowOutputEvent
from agent_framework.azure import AzureOpenAIChatClient
from agent_framework_claude import ClaudeAgent
from azure.identity import AzureCliCredential

# Suppress asyncio subprocess cleanup warnings on Windows
warnings.filterwarnings("ignore", category=ResourceWarning, message=".*unclosed transport.*")

# Load environment variables from .env file
load_dotenv()


def configure_databricks_claude():
    """Configure environment variables for Claude Agent SDK to use Databricks endpoint."""
    databricks_host = os.getenv("DATABRICKS_HOST")
    databricks_token = os.getenv("DATABRICKS_TOKEN")
    claude_model = os.getenv("DATABRICKS_CLAUDE_MODEL", "databricks-claude-opus-4-5")
    
    if databricks_host and databricks_token:
        # Set Anthropic environment variables to use Databricks endpoint
        os.environ["ANTHROPIC_MODEL"] = claude_model
        os.environ["ANTHROPIC_BASE_URL"] = f"{databricks_host.rstrip('/')}/serving-endpoints/anthropic"
        os.environ["ANTHROPIC_AUTH_TOKEN"] = databricks_token
        os.environ["ANTHROPIC_DEFAULT_OPUS_MODEL"] = claude_model
        os.environ["ANTHROPIC_CUSTOM_HEADERS"] = "x-databricks-use-coding-agent-mode: true"
        return True
    return False


async def main():
    # Get the Azure OpenAI endpoint from environment
    openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    project_endpoint = os.getenv("AZURE_AI_PROJECT_ENDPOINT")
    databricks_host = os.getenv("DATABRICKS_HOST")
    
    if not openai_endpoint:
        raise ValueError("AZURE_OPENAI_ENDPOINT environment variable is not set. Please check your .env file.")
    
    print(f"Using Azure OpenAI Endpoint: {openai_endpoint}")
    if project_endpoint:
        print(f"Azure AI Foundry Project: {project_endpoint}")
    
    # Configure Databricks Claude endpoint for Claude Agent SDK
    using_databricks = configure_databricks_claude()
    if using_databricks:
        print(f"Using Databricks Claude Endpoint: {databricks_host}/serving-endpoints/anthropic")
        print(f"Claude Model: {os.getenv('ANTHROPIC_MODEL')}")
    
    # Create an Azure OpenAI agent as a copywriter
    chat_client = AzureOpenAIChatClient(
        credential=AzureCliCredential(),
        endpoint=openai_endpoint
    )

    writer = chat_client.as_agent(
        instructions="You are a concise copywriter. Provide a single, punchy marketing sentence based on the prompt.",
        name="writer",
    )

    # Create a Claude agent as a reviewer using Claude Agent SDK
    # This now works with Databricks via the configured environment variables!
    reviewer = ClaudeAgent(
        instructions="You are a thoughtful reviewer. Give brief feedback on the previous assistant message.",
        name="reviewer",
    )

    # Build a sequential workflow: writer -> reviewer
    workflow = SequentialBuilder().participants([writer, reviewer]).build()

    print("\n--- Running Multi-Agent Workflow ---")
    print("Writer: Azure OpenAI (GPT-4)")
    print("Reviewer: Claude Agent SDK via Databricks Claude Opus 4.5\n")

    # Run the workflow
    async for event in workflow.run_stream("Write a tagline for a budget-friendly electric bike."):
        if isinstance(event, WorkflowOutputEvent):
            messages = cast(list[ChatMessage], event.data)
            for msg in messages:
                name = msg.author_name or ("assistant" if msg.role == Role.ASSISTANT else "user")
                print(f"[{name}]: {msg.text}\n")


if __name__ == "__main__":
    import sys
    import io
    
    # Run the async main function
    asyncio.run(main())
    
    # Suppress cleanup errors on Windows by redirecting stderr briefly
    sys.stderr = io.StringIO()