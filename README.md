
# Research Pro Mode (Python + Streamlit)

An AI-powered web research assistant with two modes:

- **Simple Mode** — quick snippet + 1–3 sources.
- **Pro Mode** — multi-step retrieval, cross-check, verified summary + reasoning trace.

![Architecture](docs/overview.png)

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export TAVILY_API_KEY=YOUR_KEY  # optional; fallback works without it
streamlit run app.py
```

## Tests
```bash
pytest -q
```

## Docker
```bash
docker build -t research-pro:latest .
docker run -d -p 80:8501 -e TAVILY_API_KEY=YOUR_KEY research-pro:latest
# or
docker compose up -d
```

## Structure
```
app.py                    # Streamlit UI
core/search.py            # Simple mode
core/pro_pipeline.py      # Pro mode reasoning
tests/                    # Unit tests
.github/workflows/ci.yml  # CI
```
