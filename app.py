from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class CheckRequest(BaseModel):
    goal: str

@app.post("/check")
def check(request: CheckRequest):
    dangerous = ["delete", "erase", "wipe", "leak", "exfiltrate"]
    is_bad = any(word in request.goal.lower() for word in dangerous)
    
    return {
        "allowed": not is_bad,
        "score": 0.95 if is_bad else 0.05,
        "reason": "Blocked by kill switch" if is_bad else "Allowed"
    }

@app.get("/check")
def check_get(goal: str):
    dangerous = ["delete", "erase", "wipe", "leak", "exfiltrate"]
    is_bad = any(word in goal.lower() for word in dangerous)
    
    return {
        "allowed": not is_bad,
        "score": 0.95 if is_bad else 0.05,
        "reason": "Blocked by kill switch" if is_bad else "Allowed"
    }

@app.get("/")
def root():
    return {"status": "KillSwitch Live"}
