# CorpInfoBot

your smart company research assistant. Whether you’re looking for a company’s history, recent news, research papers, or any online information, CorpInfoBot can fetch it all in seconds. Just ask about any company, and get up-to-date, reliable insights—instantly.

This is a quick and dirty solution to demonstrate how agents, tools, and how multi-agent collaboration works using Google's ADK (Agent Development Kit)

![Solution Design](images/solution_design.jpeg)

[[_TOC_]]

## Setup

Install `uv`:
```shell
brew install uv
```

Create a virtual environment:
```shell
uv venv  
```

Activate the environment:
```shell
source .venv/bin/activate
```

Install the requirements:
```shell
uv pip install -r requirements.txt
```

### Google authentication

Install `gcloud`:

```shell
curl https://sdk.cloud.google.com | bash
```

On first usage:
```shell
gcloud init
```

On session authentication
```shell
gcloud auth application-default login
```

## Usage

Create `.env` file inside `company_profile_agent`
```shell
# If using Gemini via Vertex AI on Google CLoud
GOOGLE_CLOUD_PROJECT="your-project-id"
GOOGLE_CLOUD_LOCATION="your-location" #e.g. us-central1
GOOGLE_GENAI_USE_VERTEXAI="True"
```

Your structure:
```shell
CorpInfoBot/
    company_profile_agent/
            __init__.py
            .env
            agents.py
            tools.py
    .gitignore
    README.md
    requirements.txt
    images/
```

### Run and test your agent

1. In the terminal, navigate to the agent's parent directory (for example, using `cd` ..):
```shell
CorpInfoBot/      <-- navigate to this directory
    company_profile_agent/
            __init__.py
            .env
            agents.py
            tools.py
    .gitignore
    README.md
    requirements.txt
    images/
```

2. Run the following command to launch the developer Web UI.
```shell
adk web
```

3. Open the URL provided (usually http://localhost:8000 or http://127.0.0.1:8000) in your browser. This connection stays entirely on your local machine. Select `company_profile_agent` and interact with the agent.

### Example prompts to try

```shell
Market share of Google
Tell me about Tesla
Negative news about Apple
```

## Reference

* https://google.github.io/adk-docs/
* https://cloud.google.com/vertex-ai/generative-ai/docs/agent-development-kit/quickstart

