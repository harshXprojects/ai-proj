import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

def analyze(logs, dockerfile):
    prompt = f"""
You are a DevOps expert. Analyze the following Docker logs and Dockerfile.

DOCKER LOGS:
{logs}

DOCKERFILE:
{dockerfile}

Return your analysis in this exact JSON format:
{{
  "errors_found": ["list of errors you spotted in logs"],
  "dockerfile_issues": ["list of issues in dockerfile"],
  "security_problems": ["any security concerns"],
  "suggestions": ["concrete improvement suggestions"],
  "severity": "low or medium or high"
}}

Be specific. Reference line numbers where possible. Explain WHY each issue matters.
Only return JSON, nothing else.
"""
    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    })
    
    result = response.json()["response"]
    
    try:
        # clean and parse JSON response
        clean = result.strip().replace("```json", "").replace("```", "")
        return json.loads(clean)
    except:
        return {"raw_response": result}