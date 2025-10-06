"""
AI Task Agent (Planner + React Coder)
------------------------------------
This single-file CLI agent uses the Groq API to act as:
  - a Project Planner for React apps
  - a React Code Generator (produces component code, folder structure, and explanations)

Features:
  - Two modes: "plan" and "code"
  - Interactive prompts
  - Saves outputs to files (plan.txt and generated_code.txt or .jsx files)

Requirements (in your venv):
  pip install python-dotenv groq

.env file (same folder):
  GROQ_API_KEY=your_api_key_here

Run:
  source venv/bin/activate   # mac/linux
  python task_agent.py

Notes:
  - This script calls the Groq chat completions endpoint. Adjust `model` if needed.
  - The system prompt instructs the model to behave as a React project planner and coder.

"""

import os
import sys
from dotenv import load_dotenv
from groq import Groq
import textwrap
import datetime

# Load environment variables
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")
if not API_KEY:
    print("Error: GROQ_API_KEY not found in .env. Create a .env file with GROQ_API_KEY=<your_key>")
    sys.exit(1)

client = Groq(api_key=API_KEY)

# System prompt combining planner + React code generator responsibilities
SYSTEM_PROMPT = (
    "You are an expert React developer and project planner.\n"
    "You should produce two types of outputs based on user's request:\n"
    "1) A clear development plan: features, components, folder/file structure, tech choices, and rough tasks.\n"
    "2) Production-ready React code (components, hooks, and optional styling).\n"
    "When asked for 'plan', give a concise plan.\n"
    "When asked for 'code', return only the code block(s) requested and short comments explaining file purpose.\n"
    "If the user asks for both, return the plan first and then the code.\n"
    "Always assume modern React (functional components + hooks). Use Tailwind or plain CSS only if requested.\n"
)

# Helper to call Groq chat completion
def call_groq_chat(messages, model="llama3-8b-8192", max_tokens=1000, temperature=0.2):
    try:
        resp = client.chat.completions.create(
            model=model,
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature,
        )
        # Groq response shape mirrors OpenAI-style responses
        return resp.choices[0].message.content
    except Exception as e:
        return f"[ERROR] Request failed: {e}"

def get_ai_reply(user_input):
    """
    Simple wrapper to return AI reply for a given user input.
    """
    from groq import Groq
    import os
    from dotenv import load_dotenv

    load_dotenv()
    API_KEY = os.getenv("GROQ_API_KEY")
    client = Groq(api_key=API_KEY)

    system_prompt = "You are a helpful AI assistant. Answer any question the user asks."


    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input}
    ]

    resp = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=messages,
        max_tokens=1000,
        temperature=0.2,
    )

    return resp.choices[0].message.content


# Create plan
def generate_plan(requirements_text):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Create a detailed React project plan for the following requirements:\n{requirements_text}\nBe concrete: list components, files, example folder tree, state management choice, and milestones with estimated time."}
    ]
    return call_groq_chat(messages, max_tokens=800)

# Generate code for a specific feature or file
def generate_code(requirements_text, language_hint="react", filename_hint=None):
    user_msg = (
        f"Generate production-ready {language_hint} code for this request:\n{requirements_text}\n"
        "Return only code blocks with minimal wrapper explanation. If multiple files are needed, show each file with a header like 'FILE: src/components/MyComponent.jsx' followed by the file content."
    )
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_msg}
    ]
    return call_groq_chat(messages, max_tokens=1500)

# Save outputs to a timestamped file
def save_output(base_name, content):
    ts = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    safe_name = f"{base_name}_{ts}.txt"
    with open(safe_name, 'w', encoding='utf-8') as f:
        f.write(content)
    return safe_name

# Simple CLI
def main():
    print("AI Task Agent — Planner & React Coder")
    print("Modes: 1) plan  2) code  3) both  4) exit")

    while True:
        mode = input("Choose mode (plan/code/both/exit): ").strip().lower()
        if mode in ("exit", "quit", "4"):
            print("Bye 👋")
            break
        if mode not in ("plan", "code", "both"):
            print("Please enter 'plan', 'code', 'both', or 'exit'.")
            continue

        print("\nEnter your project requirements or feature description. Be specific (e.g., 'todo app with localStorage and filters', 'auth flow with Firebase').")
        print("Finish your input with an empty line (press Enter twice).")

        # Multi-line input
        lines = []
        while True:
            line = input()
            if line == "":
                break
            lines.append(line)
        requirements = "\n".join(lines).strip()
        if not requirements:
            print("No requirements provided — try again.")
            continue

        # Plan
        plan_text = ""
        code_text = ""
        if mode in ("plan", "both"):
            print("\nGenerating plan — this may take a few seconds...")
            plan_text = generate_plan(requirements)
            print("\n--- PLAN ---\n")
            print(plan_text)
            plan_file = save_output('plan', plan_text)
            print(f"Plan saved to {plan_file}")

        if mode in ("code", "both"):
            print("\nGenerating code — this may take a few seconds...")
            code_text = generate_code(requirements)
            print("\n--- GENERATED CODE ---\n")
            print(code_text)
            code_file = save_output('generated_code', code_text)
            print(f"Generated code saved to {code_file}")

        print("\nDone. You can run another request or type 'exit'.\n")

if __name__ == '__main__':
    main()
