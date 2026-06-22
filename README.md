# StudyForge — AI-Powered Study Assistant CLI

A command-line study assistant built with the Gemini API (gemini-2.0-flash). Enter any topic and receive a structured study plan, then ask follow-up questions in a continuing session.

---

## Setup

```bash
# 1. Clone the repo and install dependencies
pip install -r requirements.txt

# 2. Get your free API key at https://aistudio.google.com
# 3. Create your .env file
cp .env.example .env
# Edit .env and paste your key as: GEMINI_API_KEY=your_key_here

# 4. Run
python study_assistant.py
```

---

## Features

- **Topic Input** — enter any subject; receive a clean numbered study plan with subtopics in recommended order
- **Chat Loop** — ask follow-up questions; the model retains full context within the session
- **Engineered System Prompt** — specific role, strict output format, length constraints, and explicit "do not" rules
- **Exit + Summary** — type `quit` or `exit` to end; prints topic studied and total questions asked

---

## Prompt Engineering Writeup (200 words)

### 1. What role did you assign in your system prompt, and why did you choose that framing?

The model is assigned the role of **StudyForge**, a "focused academic study planner for university students." The name and framing matter: a named persona with a specific audience (university students) produces more targeted, structured output than a generic instruction like "you are a helpful assistant." The framing signals to the model that responses should be practical and educational rather than conversational, which shapes the tone of every reply without having to re-specify it each turn.

### 2. What format did you specify for the study plan output, and how did you enforce it in the prompt?

The prompt defines an exact template using literal characters — numbered entries, an arrow (`→`) for descriptions, a divider line, and explicit footer fields (`ESTIMATED TIME`, `START HERE`). This is enforced through two mechanisms: (a) the template is shown verbatim in the system prompt so the model treats it as a copy target, and (b) explicit "do not" rules ban competing formats (markdown headers, bullet symbols) that would otherwise appear by default. Constraining both what to use and what not to use produces reliable, consistent output across different topics.

### 3. What happens if you remove the system prompt entirely?

Without the system prompt, the model responds in free-form prose with markdown headers and bullet points — the structure varies with every topic and the response length is unpredictable. The "START HERE" and "ESTIMATED TIME" fields disappear completely, and the model sometimes adds unrequested caveats or preamble before the actual plan. The system prompt is what converts a generic chat response into a repeatable, structured output format.

---

## Screenshot

*(Add a screenshot of your terminal here showing the tool running — required for submission)*

---

## Project Structure

```
study_assistant/
├── study_assistant.py   # Main CLI tool
├── requirements.txt     # Dependencies
├── .env.example         # Template for API key (safe to commit)
├── .gitignore           # Excludes .env from git
└── README.md            # This file
```

---

*SAE DTU · FORGETRACK 2026 · Tech Track · Week 03*
