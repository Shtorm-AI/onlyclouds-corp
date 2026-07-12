import os, random, uuid
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="OnlyClouds Corp", version="1.0.0")

db = {
    "users": {},
    "balance": 0.0,
    "value": 0.01
}

class RegisterReq(BaseModel):
    username: str

class InvestReq(BaseModel):
    username: str
    amount: float

class WithdrawReq(BaseModel):
    user_id: str
    amount: float

@app.get("/", response_class=HTMLResponse)
def root():
    return f"""
    <b>☁️ OnlyClouds Corp</b>
    <i>«Ваши деньги — наш воздух»</i>

    Капитализация: <b>${db['value']:.2f}</b>

    <hr>
    <a href='/docs'>📋 API</a> | <a href='/balance'>💰 Баланс</a>
    """

@app.get("/balance")
def balance():
    return {"cash": f"${db['balance']:.2f}", "valuation": f"${db['value']:.2f}"}

@app.post("/register")
def register(req: RegisterReq):
    if req.username in db["users"]:
        raise HTTPException(400, "Уже в облаках")
    uid = str(uuid.uuid4())[:8]
    db["users"][req.username] = {"id": uid, "invested": 0.0}
    return {"user_id": uid, "msg": f"{req.username}, ты в игре! 🤝"}

@app.post("/invest")
def invest(req: InvestReq):
    if req.username not in db["users"]:
        raise HTTPException(404, "Регайся сначала")
    if req.amount <= 0:
        raise HTTPException(400, "Воздух должен быть > 0")
    db["users"][req.username]["invested"] += req.amount
    db["balance"] += req.amount
    db["value"] += req.amount * random.uniform(1.5, 3.0)
    return {"msg": f"💨 {req.username} вдунул ${req.amount:.2f}!", "valuation": f"${db['value']:.2f}"}

@app.post("/withdraw")
def withdraw(req: WithdrawReq):
    if req.amount > 5:
        return {"error": "Макс $5, остальное реинвестируется в воздух"}
    return {"msg": f"💸 Вывод ${req.amount:.2f} одобрен! Держи пятёрку!", "status": "богат"}

@app.post("/ai_idea")
def ai_idea():
    ideas = [
        "Блокчейн-платформа для учёта выдуманных доходов",
        "Подписка на премиум-воздух с доставкой ветра",
        "Курс «Как стать миллионером» — продавать этот курс",
        "Аренда виртуальных голубей для NFT-доставки"
    ]
    return {"idea": random.choice(ideas), "potential": "бесконечный"}

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
