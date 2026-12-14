import time
import uuid
from enum import Enum

from pydantic import BaseModel
from sqlmodel import Field, SQLModel


class LeadStage(str, Enum):
    NEW = "NEW"
    QUALIFIED = "QUALIFIED"
    CONTACTED = "CONTACTED"
    PROPOSAL_SENT = "PROPOSAL_SENT"
    WON = "WON"
    LOST = "LOST"

class InvoiceStatus(str, Enum):
    DRAFT = "DRAFT"
    ISSUED = "ISSUED"
    PAID = "PAID"
    CANCELLED = "CANCELLED"

class Lead(SQLModel, table=True):
    __tablename__ = "leads"
    
    id: int | None = Field(default=None, primary_key=True)
    uuid: str = Field(default_factory=lambda: str(uuid.uuid4()), index=True)
    business_name: str
    category: str
    city: str = "Bengaluru"
    contact_person: str | None = None
    contact_channel: str = "WhatsApp"
    contact_info: str | None = None
    status: LeadStage = Field(default=LeadStage.NEW)
    estimated_value_inr: float = Field(default=0.0)
    notes: str | None = None
    created_at: float = Field(default_factory=time.time)
    updated_at: float = Field(default_factory=time.time)

class Offer(SQLModel, table=True):
    __tablename__ = "offers"
    
    id: int | None = Field(default=None, primary_key=True)
    title: str
    niche: str
    price_inr: float
    deliverables_summary: str
    created_at: float = Field(default_factory=time.time)

class Proposal(SQLModel, table=True):
    __tablename__ = "proposals"
    
    id: int | None = Field(default=None, primary_key=True)
    uuid: str = Field(default_factory=lambda: str(uuid.uuid4()), index=True)
    lead_id: int = Field(foreign_key="leads.id")
    offer_id: int = Field(foreign_key="offers.id")
    custom_pitch: str
    pricing_inr: float
    created_at: float = Field(default_factory=time.time)

class Invoice(SQLModel, table=True):
    __tablename__ = "invoices"
    
    id: int | None = Field(default=None, primary_key=True)
    uuid: str = Field(default_factory=lambda: str(uuid.uuid4()), index=True)
    lead_id: int = Field(foreign_key="leads.id")
    amount_inr: float
    currency: str = "INR"
    status: InvoiceStatus = Field(default=InvoiceStatus.DRAFT)
    payment_reference: str | None = None
    paid_at: float | None = None
    created_at: float = Field(default_factory=time.time)

class GrowthKit(BaseModel):
    business_name: str
    niche: str
    city: str
    social_captions: list[str]
    whatsapp_catalog_copy: str
    promotional_hooks: list[str]
    outreach_pitch: str
