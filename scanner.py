"""Compare supplied bid/ask quotes across exchanges; no trading or live feed."""
from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime, timezone
from itertools import permutations

@dataclass(frozen=True)
class Quote:
    exchange: str
    symbol: str
    bid: Decimal
    ask: Decimal
    fee_bps: Decimal
    at: datetime

    def __post_init__(self):
        if not self.exchange.strip() or not self.symbol.strip():
            raise ValueError("Exchange and symbol required")
        if not all(v.is_finite() for v in (self.bid, self.ask, self.fee_bps)):
            raise ValueError("Values must be finite")
        if not (0 < self.bid <= self.ask and 0 <= self.fee_bps < 10000):
            raise ValueError("Invalid quote")
        if self.at.tzinfo is None:
            raise ValueError("Timezone required")

def scan(quotes: list[Quote], now: datetime, max_age_seconds=30, quantity=Decimal("1")):
    if not quantity.is_finite() or quantity <= 0:
        raise ValueError("Quantity must be positive")
    fresh = [q for q in quotes if 0 <= (now-q.at).total_seconds() <= max_age_seconds]
    rows = []
    for buy, sell in permutations(fresh, 2):
        if buy.symbol != sell.symbol or buy.exchange == sell.exchange:
            continue
        cost = buy.ask * quantity * (1 + buy.fee_bps/10000)
        revenue = sell.bid * quantity * (1 - sell.fee_bps/10000)
        profit = revenue-cost
        if profit <= 0:
            continue
        rows.append({"symbol":buy.symbol,"buy":buy.exchange,"sell":sell.exchange,
                     "cost":str(cost.quantize(Decimal(".01"))),
                     "profit":str(profit.quantize(Decimal(".01"))),
                     "return_bps":str((profit/cost*10000).quantize(Decimal(".01")))})
    return sorted(rows,key=lambda row:Decimal(row["return_bps"]),reverse=True)
