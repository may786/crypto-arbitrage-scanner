from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from scanner import Quote, scan
app = FastAPI(title="QuoteLens",version="0.1.0")

class InputQuote(BaseModel):
    exchange: str = Field(min_length=1,max_length=80)
    symbol: str = Field(min_length=1,max_length=20)
    bid: Decimal
    ask: Decimal
    fee_bps: Decimal = Decimal("10")
    at: datetime

class ScanRequest(BaseModel):
    quotes: list[InputQuote] = Field(max_length=150)
    quantity: Decimal = Decimal("1")

@app.get("/",response_class=HTMLResponse)
def home():
    return Path(__file__).with_name("dashboard.html").read_text()

@app.get("/api/sample")
def sample():
    now = datetime.now(timezone.utc)
    return {"mode":"synthetic","quotes":[
        {"exchange":"Demo A","symbol":"BTC/USD","bid":"59980","ask":"60000","fee_bps":"10","at":now},
        {"exchange":"Demo B","symbol":"BTC/USD","bid":"60250","ask":"60270","fee_bps":"10","at":now},
        {"exchange":"Demo C","symbol":"BTC/USD","bid":"60020","ask":"60035","fee_bps":"15","at":now}]}

@app.post("/api/scan")
def compare(data: ScanRequest):
    try:
        return scan([Quote(**q.model_dump()) for q in data.quotes],datetime.now(timezone.utc),quantity=data.quantity)
    except (ValueError,ArithmeticError) as exc:
        raise HTTPException(422,str(exc))
