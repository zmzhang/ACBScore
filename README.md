# Analytical Chemistry Assignment Grader

An intelligent agent for grading analytical chemistry assignments using multimodal AI via OpenRouter.

## Features

- Upload images of student work and reference answers
- Utilizes multimodal LLMs (e.g., GPT-4o) for image analysis and intelligent grading
- Assigns scores based on AI analysis
- Provides specific deduction points with relevant analysis and suggestions

## Installation

```bash
pip install -r requirements.txt
```

Set your OpenRouter API key as an environment variable:

**For PowerShell (Windows):**
```powershell
$env:OPENROUTER_API_KEY = "your_api_key_here"
```

**For bash/Unix/Linux:**
```bash
export OPENROUTER_API_KEY=your_api_key_here
```

## Usage

Run the web application:

```bash
python app.py
```

Then open http://127.0.0.1:5000/ in your browser.

Upload images for the reference answer and student assignment, then click "Grade" to see the AI-powered results.

## Development

Run tests:
```bash
python -m unittest tests/
```