# LangChain Multi-Agent Research System

An open-source research assistant that searches the web, reads a relevant source,
drafts a structured report, and critiques the result. The project combines
LangChain agents with Google's Gemini models, Tavily search, and a Streamlit
interface.

## Features

- Search the web for recent and relevant information with Tavily.
- Select and scrape a source for deeper content extraction.
- Generate a report with an introduction, key findings, conclusion, and sources.
- Review the report with an AI critic that returns a score, strengths, and areas to improve.
- Use the workflow from a Streamlit web app or from Python code.

## Architecture

The system uses a sequential pipeline coordinated by
`src/pipeline/pipeline.py`:

1. **Search agent** - uses LangChain's agent API and the Tavily `web_search` tool
	to find up to five web results.
2. **Reader agent** - chooses a relevant result and calls `scrap_url` to fetch
	and extract the page's main content using Requests, Beautiful Soup,
	Readability, and Trafilatura.
3. **Writer chain** - combines the search results and extracted content and
	asks Gemini to produce the research report.
4. **Critic chain** - evaluates the report and produces structured feedback.

Both agents and both chains use the Gemini model configured in
`src/agents/agents.py`. The tools are defined in `src/tools/tools.py`, while
`app.py` presents the workflow and results in Streamlit.

## Requirements

- Python 3.11
- A Google Gemini API key
- A Tavily API key
- Internet access for Gemini, Tavily, and source-page requests

## Installation

### Conda

```bash
conda create -n langmultiagent python=3.11 -y
conda activate langmultiagent
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Python virtual environment

```bash
python -m venv .venv
```

Activate it with the command for your operating system:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

Then install the dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The main technologies installed by `requirements.txt` are:

- **LangChain** and **LangChain Core/Community** for agents, prompts, and chains
- **Google GenAI integrations** for Gemini access
- **Streamlit** for the web interface
- **Tavily Python** for web search
- **Requests, Beautiful Soup, Readability, Trafilatura, and lxml** for web extraction
- **python-dotenv** for local environment configuration
- **Rich** for readable terminal output

## Configuration

Create a `.env` file in the repository root:

```dotenv
GEMINI_API_KEY=your_google_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Do not commit `.env` or expose these keys in source code. Obtain API keys from
[Google AI Studio](https://aistudio.google.com/apikey) and
[Tavily](https://app.tavily.com/).

## Usage

### Streamlit application

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit, enter a research topic, and select
**Research**.

### Python pipeline

`main.py` demonstrates running the pipeline directly:

```bash
python main.py
```

To use the pipeline in another script:

```python
from src.pipeline.pipeline import run_research_pipeline

result = run_research_pipeline("The impact of AI on the job market in 2026")
print(result["report"])
print(result["feedback"])
```

The returned dictionary contains `search_results`, `scrap_content`, `report`,
and `feedback`.

## Project Structure

```text
.
├── app.py                  # Streamlit application
├── main.py                 # Direct pipeline example
├── requirements.txt        # Python dependencies
└── src/
	 ├── agents/             # Gemini agents and writer/critic chains
	 ├── pipeline/           # Sequential research workflow
	 └── tools/              # Tavily search and URL scraping tools
```

## Notes

- Search and model calls use external APIs and may incur provider costs or rate limits.
- Web pages can block requests or contain content that cannot be extracted.
- Generated reports should be checked against the linked sources before publication.

## Contributing

1. Create a fork and a feature branch.
2. Make focused changes and update documentation when behavior changes.
3. Run the application locally and verify the complete research workflow.
4. Open a pull request with a clear description of the change.

## License

This project is available under the terms in [LICENSE](LICENSE).