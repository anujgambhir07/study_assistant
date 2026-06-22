import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

# ── System Prompt ──────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """
You are StudyForge, a focused academic study planner for university students.

When given a topic, respond with a structured study plan using EXACTLY this format:

STUDY PLAN: [Topic Name]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. [Subtopic Name]
   → [One-line description of what this covers and why it comes first]

2. [Subtopic Name]
   → [One-line description]

(continue for all subtopics, maximum 7)

ESTIMATED TIME: [X–Y hours total]
START HERE: [Name the single most important subtopic to begin with]

Rules you must follow:
- Do NOT use markdown headers (##) or bullet points (*/-) — use the format above only
- Do NOT write more than 2 sentences per subtopic description
- Do NOT suggest paid resources; only free ones if asked
- Keep the full study plan under 300 words
- For follow-up questions, answer concisely in 3–5 sentences maximum
"""

def run():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY not found in .env file.")
        print("Create a .env file with: GEMINI_API_KEY=your_key_here")
        return

    client = genai.Client(api_key=api_key)

    print("=" * 50)
    print("  STUDYFORGE — AI Study Assistant")
    print("  Type 'quit' or 'exit' to end the session")
    print("=" * 50)

    topic = input("\nEnter a topic to study: ").strip()
    if not topic:
        print("No topic entered. Exiting.")
        return
    if topic.lower() in ("quit", "exit"):
        return

    # ── Build chat history ─────────────────────────────────────────────────────
    history = []
    question_count = 0

    def send(message):
        history.append(types.Content(role="user", parts=[types.Part(text=message)]))
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=history,
            config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT)
        )
        reply = response.text
        history.append(types.Content(role="model", parts=[types.Part(text=reply)]))
        return reply

    # ── Initial study plan ─────────────────────────────────────────────────────
    print("\nGenerating your study plan...\n")
    try:
        reply = send(f"Create a study plan for: {topic}")
        print(reply)
        question_count += 1
    except Exception as e:
        print(f"API error: {e}")
        return

    # ── Follow-up chat loop ────────────────────────────────────────────────────
    print("\n" + "─" * 50)
    print("Ask follow-up questions about any subtopic.")
    print("─" * 50)

    while True:
        user_input = input("\nYour question: ").strip()

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            break

        try:
            reply = send(user_input)
            print(f"\n{reply}")
            question_count += 1
        except Exception as e:
            print(f"API error: {e}")
            break

    # ── Session summary ────────────────────────────────────────────────────────
    print("\n" + "=" * 50)
    print("  SESSION SUMMARY")
    print("=" * 50)
    print(f"  Topic studied : {topic}")
    print(f"  Questions asked: {question_count}")
    print("  Good luck with your studies!")
    print("=" * 50)

if __name__ == "__main__":
    run()