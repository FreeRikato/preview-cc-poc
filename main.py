import asyncio
import os
import sys

from dotenv import load_dotenv
from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    TextBlock,
    ToolUseBlock,
    query,
)

load_dotenv()


async def main() -> None:
    if len(sys.argv) < 2:
        print('Usage: python3 main.py "Your prompt here"')
        sys.exit(1)

    raw_user_prompt = sys.argv[1]

    augmented_prompt = (
        f"{raw_user_prompt}. "
        "Requirements:\n"
        "1. Create a directory named 'assets' if it does not already exist.\n"
        "2. Generate the solution as a single HTML file with INLINE CSS and INLINE JavaScript.\n"
        "3. Save the file inside the 'assets' directory with a relevant filename (e.g., index.html)."
    )

    auth_token = os.getenv("ANTHROPIC_AUTH_TOKEN")
    base_url = os.getenv("ANTHROPIC_BASE_URL")
    sonnet_model = os.getenv("ANTHROPIC_DEFAULT_SONNET_MODEL")

    if not auth_token or not base_url or not sonnet_model:
        print("Error: Missing GLM proxy configuration in .env")
        print("Please ensure ANTHROPIC_AUTH_TOKEN and ANTHROPIC_BASE_URL are set.")
        sys.exit(1)

    options = ClaudeAgentOptions(
        permission_mode="acceptEdits",
        model="claude-3-5-sonnet-20241022",
        env={
            "ANTHROPIC_AUTH_TOKEN": auth_token,
            "ANTHROPIC_BASE_URL": base_url,
            "ANTHROPIC_DEFAULT_SONNET_MODEL": sonnet_model,
        },
    )

    print(f"🤖 Agent working on: '{raw_user_prompt}'...")
    print("------------------------------------------------")

    try:
        async for message in query(prompt=augmented_prompt, options=options):
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, TextBlock):
                        print(block.text, end="", flush=True)
                    elif isinstance(block, ToolUseBlock):
                        tool_info = ""
                        if block.name == "Write":
                            path = block.input.get('file_path', 'unknown file')
                            tool_info = f" -> Writing {path}"
                        elif block.name == "Bash":
                            cmd = block.input.get('command', '')
                            tool_info = f" -> Executing: {cmd}"

                        print(
                            f"\n[🛠️  Action: {block.name}{tool_info}]",
                            end="\n",
                            flush=True,
                        )

    except Exception as exc:
        print(f"\n\n❌ Error: {exc}")
        print("Tip: Ensure the Claude Code CLI is installed: npm install -g @anthropic-ai/claude-code")


if __name__ == "__main__":
    asyncio.run(main())
