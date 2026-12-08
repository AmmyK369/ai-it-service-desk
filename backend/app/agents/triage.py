import os
import json

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

def triage_ticket(description :str):
    
    prompt=f"""
     You are an IT Service Desk Triage Agent.

    Analyze the employee's IT issue and classify it.

    Choose one category:
    Network, Hardware, Software, Access, Other.

    Choose one priority:
    Low, Medium, High, Critical.

    Choose the appropriate team:
    Network Team, Hardware Team, Software Team,
    IT Support Team, Security Team.

    Return ONLY a valid JSON object with these fields:
    {{
        "category": "category",
        "priority": "priority",
        "assigned_team": "team",
        "reasoning": "brief explanation"
    }}

    Employee's issue:
    {description}
    """
    
    response=client.chat.completions.create(
        model=MODEL,
        messages=[
            
        {
            "role":"user",
            "content":prompt
        }
        ],
        response_format={"type":"json_object"},
        temperature=0
        
    )
    
    result = response.choices[0].message.content
    
    return json.loads(result)
    