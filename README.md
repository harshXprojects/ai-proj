# Docker AI Agent

A local AI-powered CLI tool that analyzes your running Docker containers. It pulls container logs and your Dockerfile, sends them to a locally running **Llama 3** model via [Ollama](https://ollama.com), and returns a structured report of errors, Dockerfile issues, security concerns, and improvement suggestions — all rendered in a clean terminal UI.

---

## 📁 Project Structure

```
ai-proj/
├── main.py                  # CLI entry point (argparse)
├── setup.py                 # Package setup & console script registration
├── requirements.txt         # Python dependencies
└── agent/
    ├── analyzer.py          # Orchestrates data collection → AI analysis → display
    ├── docker_tools.py      # Docker SDK helpers (logs, stats, Dockerfile reader)
    └── ollama_brain.py      # Sends prompt to Ollama (Llama 3) and parses JSON response
```

---

## 🧠 How It Works

```
  Docker Container
        │
        ▼
  agent/docker_tools.py  ──→  Fetch last 50 log lines + read Dockerfile
        │
        ▼
  agent/ollama_brain.py  ──→  Build prompt → POST to Ollama (localhost:11434)
        │                                          │
        │                              Llama 3 model responds with JSON
        ▼
  agent/analyzer.py      ──→  Parse response → Render rich tables in terminal
```

The AI returns structured JSON with five fields:
- `errors_found` — specific errors spotted in logs
- `dockerfile_issues` — problems in the Dockerfile
- `security_problems` — security concerns
- `suggestions` — concrete improvement steps
- `severity` — overall risk level (`low` / `medium` / `high`)

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Docker running locally
- [Ollama](https://ollama.com) installed with the `llama3` model pulled

```bash
# Install Ollama (macOS/Linux)
curl -fsSL https://ollama.com/install.sh | sh

# Pull the Llama 3 model
ollama pull llama3
```

### Install

```bash
git clone https://github.com/harshXprojects/ai-proj.git
cd ai-proj

pip install -r requirements.txt
# or install as a CLI tool
pip install -e .
```

> **Note:** `requirements.txt` is currently empty — install dependencies manually if needed:
> ```bash
> pip install docker requests rich
> ```

---

## 🖥️ Usage

### List running containers

```bash
python main.py --list
```

```
my-nginx — running
postgres-db — running
```

### Analyze a container

```bash
python main.py --container my-nginx
```

```bash
# With a custom Dockerfile path
python main.py --container my-nginx --dockerfile ./docker/Dockerfile.prod
```

### If installed as a package

```bash
docker-agent --list
docker-agent --container my-nginx
```

---

## 📊 Sample Output

```
Docker AI Agent Starting...

Fetching container logs...
Reading Dockerfile...
Analyzing with AI...

┌─────────────────────────────────────────┐
│           Errors Found in Logs          │
├─────────────────────────────────────────┤
│ Connection refused on port 5432         │
│ OOMKilled: memory limit exceeded        │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│            Dockerfile Issues            │
├─────────────────────────────────────────┤
│ Using latest tag — pin to a version     │
│ Running as root — add a non-root USER   │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│               Suggestions               │
├─────────────────────────────────────────┤
│ Set memory limits in docker-compose     │
│ Use multi-stage build to reduce size    │
└─────────────────────────────────────────┘

Overall Severity: HIGH
```

---

## ⚙️ Configuration

| Setting | Location | Default | Description |
|---|---|---|---|
| Ollama URL | `ollama_brain.py` | `http://localhost:11434` | Ollama API endpoint |
| Model | `ollama_brain.py` | `llama3` | Local model to use |
| Log tail lines | `docker_tools.py` | `50` | Number of log lines to fetch |
| Dockerfile path | CLI `--dockerfile` | `./Dockerfile` | Path to Dockerfile |

To swap the model (e.g. to `mistral` or `codellama`), update `MODEL` in `agent/ollama_brain.py`:

```python
MODEL = "mistral"
```

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `docker` | Python Docker SDK — connects to Docker daemon |
| `requests` | HTTP calls to Ollama API |
| `rich` | Terminal tables, panels, and colored output |

---

## 🔮 Potential Improvements

- Add `--fix` flag to auto-apply simple Dockerfile suggestions
- Stream Ollama response in real time instead of waiting
- Export analysis report to JSON or HTML
- Support remote Docker hosts via `DOCKER_HOST` env var
- Add container stats (CPU/memory) to the analysis context
