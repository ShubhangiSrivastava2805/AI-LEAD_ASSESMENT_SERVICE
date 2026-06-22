from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import engine, SessionLocal
from app.models import Base, UserDB, LeadDB, AuditLog
from app.schemas import UserCreate, LeadCreate

from fastapi import Request
from datetime import datetime
import time

from app.ai import (
    analyze_sentiment,
    summarize_text,
    faq_answer
)

app = FastAPI()

@app.middleware("http")
async def log_requests(request: Request, call_next):

    start_time = time.time()

    try:
        response = await call_next(request)

    except Exception as e:

        print(f"ERROR: {str(e)}")

        raise e

    process_time = round(
        (time.time() - start_time) * 1000,
        2
    )

    db: Session = SessionLocal()

    log = AuditLog(
        api=request.url.path,
        method=request.method,
        response_time=f"{process_time} ms",
        timestamp=str(datetime.now())
    )

    db.add(log)
    db.commit()
    db.close()

    print(
        f"{request.method} {request.url.path}"
        f" - {process_time} ms"
    )

    return response

Base.metadata.create_all(bind=engine)


# =========================
# REQUEST MODELS
# =========================

class SentimentRequest(BaseModel):
    text: str


class SummaryRequest(BaseModel):
    text: str


class FAQRequest(BaseModel):
    question: str


# =========================
# BASIC APIs
# =========================

@app.get("/")
def home():
    return {"message": "AI Assignment Running Successfully"}


@app.get("/health")
def health():
    return {"status": "UP"}


# =========================
# USER APIs
# =========================

@app.post("/users")
def create_user(user: UserCreate):

    db: Session = SessionLocal()

    new_user = UserDB(
        name=user.name,
        email=user.email
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    db.close()

    return {
        "message": "User created successfully",
        "user": {
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email
        }
    }


@app.get("/users")
def get_users():

    db: Session = SessionLocal()

    users = db.query(UserDB).all()

    result = []

    for user in users:
        result.append({
            "id": user.id,
            "name": user.name,
            "email": user.email
        })

    db.close()

    return result


@app.get("/users/{user_id}")
def get_user(user_id: int):

    db: Session = SessionLocal()

    user = db.query(UserDB).filter(UserDB.id == user_id).first()

    db.close()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email
    }


@app.delete("/users/{user_id}")
def delete_user(user_id: int):

    db: Session = SessionLocal()

    user = db.query(UserDB).filter(
        UserDB.id == user_id
    ).first()

    if not user:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db.delete(user)
    db.commit()
    db.close()

    return {
        "message": "User deleted successfully"
    }


# =========================
# AI APIs
# =========================

@app.post("/ai/sentiment")
def sentiment(request: SentimentRequest):

    result = analyze_sentiment(
        request.text
    )

    return {
        "sentiment": result
    }


@app.post("/ai/summarize")
def summarize(request: SummaryRequest):

    summary = summarize_text(
        request.text
    )

    return {
        "summary": summary
    }


@app.post("/ai/faq")
def faq(request: FAQRequest):

    answer = faq_answer(
        request.question
    )

    return {
        "answer": answer
    }

# =========================
# LEAD APIs
# =========================

@app.post("/leads")
def create_lead(lead: LeadCreate):

    db: Session = SessionLocal()

    new_lead = LeadDB(
        name=lead.name,
        age=lead.age,
        occupation=lead.occupation,
        monthly_income=lead.monthly_income
    )

    db.add(new_lead)
    db.commit()
    db.refresh(new_lead)

    db.close()

    return {
        "message": "Lead created successfully",
        "lead": {
            "id": new_lead.id,
            "name": new_lead.name,
            "age": new_lead.age,
            "occupation": new_lead.occupation,
            "monthly_income": new_lead.monthly_income
        }
    }


@app.get("/leads/{lead_id}/summary")
def lead_summary(lead_id: int):

    db: Session = SessionLocal()

    lead = db.query(LeadDB).filter(
        LeadDB.id == lead_id
    ).first()

    db.close()

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    summary = (
        f"{lead.name} is {lead.age} years old and works as "
        f"a {lead.occupation} with a monthly income of "
        f"{lead.monthly_income}."
    )

    return {
        "summary": summary
    }


@app.get("/leads/{lead_id}/risk")
def lead_risk(lead_id: int):

    db: Session = SessionLocal()

    lead = db.query(LeadDB).filter(
        LeadDB.id == lead_id
    ).first()

    db.close()

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    if lead.monthly_income >= 80000:
        risk = "LOW"
        reason = "Stable income and employment profile."

    elif lead.monthly_income >= 40000:
        risk = "MEDIUM"
        reason = "Moderate income profile."

    else:
        risk = "HIGH"
        reason = "Low income may indicate higher financial risk."

    return {
        "risk": risk,
        "reason": reason
    }