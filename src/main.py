import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx
from bs4 import BeautifulSoup
import openai

app = FastAPI()

# In a real scenario, these would be env vars
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "sk-placeholder")
openai.api_key = OPENAI_API_KEY

class ProposalRequest(BaseModel):
    url: str
    agency_service: str

async def scrape_website(url: str):
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            # Get text, remove scripts and styles
            for script in soup(["script", "style"]):
                script.decompose()
            return soup.get_text()[:5000] # Limit for token window
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to scrape {url}: {str(e)}")

@app.post("/generate-proposal")
async def generate_proposal(request: ProposalRequest):
    content = await scrape_website(request.url)
    
    prompt = f"""
    You are a world-class B2B growth strategist. 
    Target Company Website Content: {content}
    Our Agency Service: {request.agency_service}
    
    Task: 
    1. Identify one specific "Opportunity Gap" (something missing or poor) on their site that our agency service can fix.
    2. Write a hyper-personalized 3-paragraph outreach email.
       - Para 1: Specific observation about their current state (prove we looked).
       - Para 2: Explain the 'cost of inaction' (the gap).
       - Para 3: The solution and a clear a call to action.
    
    Make it punchy, professional, and avoid generic AI language like 'In today's fast-paced world'.
    """
    
    try:
        response = openai.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}]
        )
        return {"proposal": response.choices[0].message.content}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Generation failed: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
