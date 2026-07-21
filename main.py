from fastapi import FastAPI, Depends, HTTPException, Header
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

# --- Database setup ---
DATABASE_URL = "postgresql://postgres.xchgvdyuxibxldbcetus:y4b%24mW6WEm4fxCT@aws-1-ap-south-1.pooler.supabase.com:5432/postgres"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# --- Table definition ---
class LeadDB(Base):
    __tablename__ = "leads"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)
    source = Column(String)

Base.metadata.create_all(bind=engine)

# --- FastAPI setup ---
app = FastAPI()

class Lead(BaseModel):
    name: str
    email: str
    source: str

# --- Auth setup ---
API_KEY = "mysecret123"

def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

# --- Routes ---
@app.get("/")
def root():
    return {"message": "API is alive"}

@app.post("/leads")
def create_lead(lead: Lead, auth: None = Depends(verify_api_key)):
    db = SessionLocal()
    db_lead = LeadDB(name=lead.name, email=lead.email, source=lead.source)
    db.add(db_lead)
    db.commit()
    db.refresh(db_lead)
    db.close()
    return {"saved": db_lead.id}

@app.get("/leads")
def get_leads(auth: None = Depends(verify_api_key)):
    db = SessionLocal()
    leads = db.query(LeadDB).all()
    db.close()
    return leads