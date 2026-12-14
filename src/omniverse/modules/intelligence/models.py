import time
from enum import Enum

from pydantic import BaseModel
from sqlmodel import Field, SQLModel


class TradeDirection(str, Enum):
    BUY = "BUY"
    SELL = "SELL"

class CompanyProfile(BaseModel):
    symbol: str
    name: str
    industry: str
    annual_revenue_cr: float
    net_profit_margin_pct: float
    debt_to_equity: float
    moat_rating: str
    financial_health_score: float

class PaperTrade(SQLModel, table=True):
    __tablename__ = "paper_trades"
    
    id: int | None = Field(default=None, primary_key=True)
    symbol: str
    direction: TradeDirection
    quantity: int
    entry_price: float
    exit_price: float | None = None
    status: str = Field(default="OPEN")
    pnl: float | None = None
    created_at: float = Field(default_factory=time.time)
