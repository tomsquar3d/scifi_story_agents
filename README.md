# Sci-fi Story Agents

A multi-agent AI system for automated story creation using Python and AutoGen. This project uses multiple specialized AI agents working together to generate engaging short-form content about urban legends and paranormal phenomena.

## What This Code Does

The script orchestrates five AI agents that work in sequence to create complete story packages:

1. **Writer Agent** - Creates original stories (under 200 words) that blend monsters/urban legends with current events. Focuses on strong hooks and suspenseful cliffhangers.

2. **Narration Agent** - Adapts the story into a voice-over script optimized for AI text-to-speech tools with proper pacing and emotional cues.

3. **Scene Writer Agent** - Generates detailed MidJourney prompts for AI image generation, including settings, characters, mood, and art style directions.

4. **Critic Agent** - Reviews all content for quality, engagement potential, and provides actionable feedback.

5. **SEO Agent** - Provides optimized titles, descriptions, hashtags, and cross-platform promotion strategies.

## Requirements

- Python 3.x
- AutoGen library
- OpenAI API key

## Installation

```bash
pip install pyautogen openai
```

## Configuration

Before running, replace the API key in the script with your own:

```python
OPENAI_API_KEY = "your-api-key-here"
```

**Important:** For security, consider using environment variables instead of hardcoding your API key.

## Usage

Run the script:

```bash
python earthbound_legends.py
```

When prompted, enter:
- A monster or urban legend (e.g., "Mothman", "Jersey Devil")
- A current event to connect it with

The system will generate:
- A complete story
- A narration script
- Scene prompts for visuals
- Quality feedback
- SEO recommendations

## Code Structure

| Component | Description |
|-----------|-------------|
| `llm_config` | OpenAI GPT-3.5-turbo configuration |
| `extract_content()` | Extracts the last message from chat results |
| `execute_with_retries()` | Handles API rate limits with exponential backoff |
| Agent definitions | Five specialized AutoGen AssistantAgents |
| Workflow | Sequential execution pipeline |

## How the Agents Work

Each agent is an AutoGen `AssistantAgent` with:
- A detailed `system_message` defining its role and constraints
- `llm_config` pointing to GPT-3.5-turbo
- `human_input_mode` for interaction control
- `max_consecutive_auto_reply` to prevent infinite loops

The workflow chains agents together, passing output from one to the next.

---

