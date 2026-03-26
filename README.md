# Personal Research Assistant (Tool Loop)

A CLI-based AI research assistant powered by Claude that autonomously chains together tool calls to answer your questions. Given a user query, the assistant selects and executes relevant tools in a loop, then synthesizes the gathered information into a clean, readable summary.

## What It Does

When you ask a question, the assistant runs up to 3 tool-call iterations before summarizing results. Each iteration, Claude decides which tool to use next based on the conversation history:

- **Wikipedia Tool** — Fetches a Wikipedia article summary for a given topic, then uses Claude to extract key research notes and identify the birthplace/key location of a central figure associated with the topic.
- **Weather Tool** — Given a latitude and longitude, fetches a 7-day hourly forecast (temperature, rain, wind speed) from the Open-Meteo API.
- **Summarizer Tool** — Reads the full conversation history and produces a unified, user-friendly summary of all research gathered.

The chaining behavior enables compound queries like *"Tell me about Albert Einstein"* — the assistant can look up Einstein on Wikipedia, extract his birthplace coordinates, then automatically fetch the weather for that location, and finally summarize everything together.

## Installation

### Prerequisites

- Python 3.10+
- An [Anthropic API key](https://console.anthropic.com/)

### Steps

1. **Clone the repository**

   ```bash
   git clone <repo-url>
   cd personal-research-assistant-tool-loop
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate      # macOS/Linux
   venv\Scripts\activate         # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set your Anthropic API key**

   Create a `.env` file in the project root:

   ```
   ANTHROPIC_API_KEY=your_api_key_here
   ```

## Usage

Run the assistant from the project root:

```bash
python main.py
```

You will be prompted to enter a question. Type `exit` to quit.

```
What can I help you with? (type 'exit' to exit): Tell me about Marie Curie
Calling wikipedia_tool...
Calling weather_tool...
Calling summarize_tool_calls...

Marie Curie was a pioneering physicist and chemist...
```

### Example Queries

| Query | What happens |
|-------|-------------|
| `Tell me about the Eiffel Tower` | Looks up Wikipedia, extracts location coordinates, fetches weather for Paris, summarizes |
| `What's the weather like where Einstein was born?` | Looks up Einstein on Wikipedia, extracts birthplace coords, fetches weather, summarizes |
| `Tell me about the Amazon rainforest` | Looks up Wikipedia topic, extracts a key location, fetches weather, summarizes |

### How the Loop Works

1. Your query is formatted into a system prompt and added to the chat history.
2. Claude selects a tool and its parameters (structured via Pydantic).
3. The tool runs and its result is appended to chat history.
4. Steps 2–3 repeat up to **3 times**.
5. If the last tool called was not the summarizer, the assistant is explicitly instructed to summarize — guaranteeing you always get a final readable response.
6. Chat history resets for the next query.
