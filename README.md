# AI B2B Proposal Generator (MVP #2)

An automated tool for B2B agencies to identify "Opportunity Gaps" in potential clients' online presence and generate hyper-personalized outreach proposals.

## Core Workflow
1. **Input**: Target Company URL.
2. **Analysis**: Scrape website + recent news -> Identify a specific gap (e.g., lack of AI automation, poor conversion optimization, outdated design).
3. **Generation**: AI creates a 3-paragraph a customized pitch focusing on the *impact* of the gap.
4. **Output**: Ready-to-send email/proposal.

## Tech Stack
- Backend: Python/FastAPI (for scraping and AI orchestration)
- AI: OpenAI GPT-4o / Claude 3.5 Sonnet
- Frontend: Simple HTML/JS (Single Page App)
- Deployment: Vercel/Railway
