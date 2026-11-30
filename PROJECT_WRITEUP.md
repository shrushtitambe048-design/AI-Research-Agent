# AI Research Assistant Agent
### Project Submission – Agentic AI Engineer Intern

## Problem Statement
Researching a topic manually requires searching multiple websites, reading information, and organizing findings. This project automates these steps using an AI agent.

## Project Objective
To develop an AI research assistant that accepts a user goal, creates a research plan, selects tools, gathers information, and generates a structured research report.

## Solution
The application uses Google Gemini for planning and decision-making. It uses two tools:
- **Web Search:** DDGS searches the internet for relevant information.
- **Webpage Reader:** Requests and BeautifulSoup extract readable webpage content.

The agent maintains a research history to help decide its next action.

## Agentic Capabilities
1. Goal-based research planning.
2. Autonomous selection between search, read, and finish actions.
3. Use of multiple tools.
4. Error handling and retrying invalid AI decisions.
5. Structured research report generation.

## Testing
Three tool tests were executed:
- Web search test – Passed.
- Webpage reading test – Passed.
- Webpage failure handling test – Passed.

## Technologies
Python, Google Gemini API, DDGS, Requests, BeautifulSoup, and python-dotenv.

## Output
The research report is saved at `outputs/reports/research_report.md`.

## Limitations
Research quality depends on search results and webpage accessibility. The project does not independently verify every factual claim.

## Future Scope
Improve source verification, add more tools, introduce a Streamlit interface, and strengthen autonomous failure recovery.