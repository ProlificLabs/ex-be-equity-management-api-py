from datetime import datetime
from typing import Optional
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Equity Management API")

# Domain Models
class Company(BaseModel):
    id: Optional[str] = None
    name: str
    total_shares: int
    created_at: Optional[datetime] = None

class Stakeholder(BaseModel):
    id: Optional[str] = None
    company_id: str
    email: str
    name: str
    joined_at: Optional[datetime] = None

class Grant(BaseModel):
    id: Optional[str] = None
    stakeholder_id: str
    company_id: str
    shares_granted: int
    grant_date: Optional[datetime] = None
    vesting_start: datetime
    vesting_months: int
    cliff_months: int

@app.get("/health")
async def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    print("Starting Equity Management API on http://localhost:8080")
    uvicorn.run(app, host="0.0.0.0", port=8080)