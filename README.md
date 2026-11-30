
# AI Research Assistant Agent

## Project Overview

The AI Research Assistant Agent is an autonomous AI application that helps users research a given topic. It creates a research plan, searches the web, reads relevant webpages, and generates a structured research report.

The project uses Gemini AI to make decisions and select the next action based on previous research results.

## Features

- Accepts a research goal from the user.
- Automatically creates a research plan.
- Searches the web for relevant information.
- Reads webpage content.
- Makes decisions using an AI model.
- Handles invalid responses and tool failures.
- Generates a structured Markdown research report.
- Saves the report automatically.

## Technologies Used

- Python
- Google Gemini API
- DDGS (web search)
- Requests
- BeautifulSoup
- python-dotenv

## Project Structure

```text
AI-Research-Agent/
│
├── main.py
├── agent.py
├── planner.py
├── tools.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
├── DESIGN.md
│
├── outputs/
│   └── reports/
│       └── research_report.md
│
├── logs/
└── tests/
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/shrushtitambe048-design/AI-Research-Agent.git
```

2. Open the project folder:

```bash
cd AI-Research-Agent
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project folder and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

## How to Run

Run the following command:

```bash
python main.py
```

Enter a research goal when prompted.

Example:

```text
Research the applications of Agentic AI in healthcare.
```

The agent creates a research plan, performs research, and generates a Markdown report.

## Output

The generated research report is saved at:

```text
outputs/reports/research_report.md
```

## Future Improvements

- Add a user-friendly Streamlit interface.
- Improve source verification.
- Add more research tools.
- Add automated testing.
- Improve error handling and agent decision-making.

## Author

Shrushti Tambe
