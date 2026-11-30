

import json
import re

from config import client, MODEL_NAME
from tools import web_search, read_webpage


def ask_gemini(prompt):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text.strip()


def parse_decision(response_text):
    """Extract JSON even if Gemini adds Markdown formatting."""
    cleaned_text = response_text.strip()

    # Remove Markdown code fences if present
    cleaned_text = re.sub(r"^```(?:json)?\s*", "", cleaned_text)
    cleaned_text = re.sub(r"\s*```$", "", cleaned_text)

    # Extract the JSON object
    start = cleaned_text.find("{")
    end = cleaned_text.rfind("}")

    if start == -1 or end == -1:
        raise ValueError("No JSON object found in Gemini response.")

    return json.loads(cleaned_text[start:end + 1])


def run_agent(goal):
    print("\n🤖 AI Research Agent started!")
    print(f"\n🎯 Goal: {goal}")

    history = []
    collected_sources = []
    has_readable_page = False
    max_steps = 10

    for step in range(max_steps):
        print(f"\n🧠 Agent decision: Step {step + 1}")

        decision_prompt = f"""
You are an autonomous AI research agent.

USER GOAL:
{goal}

AVAILABLE TOOLS:

1. web_search(query)
   Searches the internet and returns website titles, URLs and snippets.

2. read_webpage(url)
   Reads a webpage and extracts its text.

PREVIOUS ACTIONS:
{json.dumps(history, indent=2)}

IMPORTANT RULES:
- Choose search if more information is needed.
- Choose read to inspect a useful search result.
- Do not repeat failed actions unnecessarily.
- Choose finish only after at least one webpage has been read successfully.
- Do not invent URLs.

Return ONLY one valid JSON object.

Search example:
{{"action": "search", "query": "Agentic AI healthcare applications"}}

Read example:
{{"action": "read", "url": "https://example.com"}}

Finish example:
{{"action": "finish", "reason": "Research evidence is sufficient"}}
"""

        decision = None

        # Retry if Gemini returns invalid JSON
        for attempt in range(2):
            try:
                decision_text = ask_gemini(decision_prompt)
                decision = parse_decision(decision_text)

                if decision.get("action") not in ["search", "read", "finish"]:
                    raise ValueError("Unknown action selected.")

                break

            except Exception as error:
                print(f"⚠️ Decision error: {error}")

                decision_prompt += """
Your previous response was invalid.
Return a valid JSON object only.
Do not include explanations or Markdown.
"""

        if decision is None:
            history.append({
                "action": "error",
                "result": "Gemini could not provide a valid decision after retrying."
            })
            continue

        action = decision["action"]

        # Action 1: Search the web
        if action == "search":
            query = str(decision.get("query", "")).strip()

            if not query:
                history.append({
                    "action": "search",
                    "result": "Search query was empty."
                })
                continue

            print(f"🔎 Searching: {query}")
            result = web_search(query)

            if isinstance(result, str):
                print(f"⚠️ Search problem: {result}")
                history.append({
                    "action": "search",
                    "query": query,
                    "result": result
                })
                continue

            if not result:
                print("⚠️ No search results found.")
                history.append({
                    "action": "search",
                    "query": query,
                    "result": "No search results found."
                })
                continue

            print(f"✅ Search completed. Found {len(result)} results.")

            for item in result:
                if item.get("url"):
                    collected_sources.append({
                        "title": item.get("title", ""),
                        "url": item.get("url", ""),
                        "snippet": item.get("snippet", "")
                    })

            history.append({
                "action": "search",
                "query": query,
                "result": result
            })

        # Action 2: Read a webpage
        elif action == "read":
            url = str(decision.get("url", "")).strip()

            if not url.startswith(("http://", "https://")):
                print("⚠️ Invalid webpage URL.")
                history.append({
                    "action": "read",
                    "result": "Invalid URL. Choose a valid search result URL."
                })
                continue

            print(f"🌐 Reading webpage: {url}")
            result = read_webpage(url)

            if (
                not isinstance(result, str)
                or not result.strip()
                or result.startswith("Could not read webpage:")
                or result == "The webpage contains no readable text."
            ):
                print(f"⚠️ Could not read webpage: {result}")
                history.append({
                    "action": "read",
                    "url": url,
                    "result": str(result)[:1000],
                    "status": "failed"
                })
                continue

            print("✅ Webpage read successfully.")
            has_readable_page = True

            history.append({
                "action": "read",
                "url": url,
                "result": result[:8000],
                "status": "success"
            })

        # Action 3: Finish research
        elif action == "finish":
            if has_readable_page:
                print("🏁 Gemini decided that research is sufficient.")
                break

            print("⚠️ Not enough evidence yet. The agent must search and read a webpage.")

            history.append({
                "action": "finish",
                "result": "Cannot finish: no webpage has been read successfully."
            })

    # Do not create unsupported findings
    if not has_readable_page:
        print("\n⚠️ Research could not collect enough readable evidence.")

        return f"""# Research Report

## Research Goal
{goal}

## Research Status
Insufficient evidence was collected to prepare a reliable research report.

## Limitations
The agent could not successfully read a webpage during this run.
Please run the research again or check the search and webpage-reading tools.

No unsupported findings have been generated.
"""

    # Prepare the final report using collected research
    print("\n📝 Preparing final research report...")

    report_prompt = f"""
You are a professional research assistant.

USER GOAL:
{goal}

RESEARCH HISTORY:
{json.dumps(history, indent=2)}

SEARCH SOURCES:
{json.dumps(collected_sources, indent=2)}

Prepare a structured Markdown report with:

1. Executive Summary
2. Key Findings
3. Sources (use only URLs present in SEARCH SOURCES)
4. Conclusion
5. Limitations

IMPORTANT:
- Base findings on successfully read webpage content.
- Do not invent facts, statistics, titles or sources.
- Do not treat search snippets as verified webpage content.
- Mention when evidence is limited or missing.
- If a claim is not supported by the collected research, leave it out.
"""

    report = ask_gemini(report_prompt)

    print("\n========== FINAL RESEARCH REPORT ==========\n")
    print(report)

    return report
