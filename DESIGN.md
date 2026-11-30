
# System Design – AI Research Assistant Agent

## 1. Architecture Overview

The AI Research Assistant Agent follows an autonomous agent architecture. It receives a research goal, creates a plan, selects tools, collects information, and generates a final report.

## 2. Architecture Diagram

```mermaid
flowchart TD
    A[User Research Goal] --> B[Main Application]
    B --> C[Research Planner]
    C --> D[Gemini AI Agent]
    D --> E{Choose Next Action}
    E -->|Search| F[Web Search Tool - DDGS]
    E -->|Read| G[Webpage Reader - Requests and BeautifulSoup]
    F --> H[Research History]
    G --> H
    H --> D
    D -->|Finish| I[Report Generator]
    I --> J[Markdown Research Report]
    J --> K[Save Report]
```

## 3. Components

### Main Application
- Accepts the research goal.
- Displays the research plan.
- Starts the autonomous agent.
- Saves the final report.

### Research Planner
- Uses Gemini AI to create a plan.
- Breaks the research goal into smaller steps.

### AI Agent
- Uses Gemini AI to decide the next action.
- Chooses between searching, reading, and finishing.
- Uses previous actions to guide decisions.
- Retries invalid decisions.

### Web Search Tool
- Uses DDGS to search for relevant webpages.
- Returns website titles, URLs, and snippets.

### Webpage Reader
- Uses Requests to access webpages.
- Uses BeautifulSoup to extract readable text.

### Report Generator
- Uses collected research information.
- Generates a structured Markdown report.
- Saves the report in the outputs/reports folder.

## 4. Error Handling and Recovery

- Retries invalid AI decisions.
- Handles failed searches.
- Handles webpages that cannot be accessed.
- Prevents report generation when no webpage has been read successfully.

## 5. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| AI Model | Google Gemini |
| Web Search | DDGS |
| Webpage Reading | Requests |
| HTML Parsing | BeautifulSoup |
| Environment Variables | python-dotenv |
| Report Format | Markdown |
