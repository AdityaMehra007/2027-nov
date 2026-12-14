"""Omniverse Global Opportunity & Career Intelligence Subsystem (PROJECT ONE)."""

from omniverse.modules.opportunities.beachhead import (
    AuditDeliverable,
    BeachheadAuditGenerator,
)
from omniverse.modules.opportunities.company_intelligence import (
    CompanyIntelligenceRegistry,
    CompanyRecord,
    RegistrySource,
)
from omniverse.modules.opportunities.engine import GlobalOpportunityEngine
from omniverse.modules.opportunities.models import (
    CareerMatch,
    OpportunityType,
    StartupDeal,
    TenderViability,
)
from omniverse.modules.opportunities.scoring import (
    OpportunityScorer,
    ScoredOpportunity,
)
from omniverse.modules.opportunities.taxonomy import (
    CustomerCategory,
    CustomerTaxonomy,
    RevenueModel,
    RevenueModelCatalogue,
)

__all__ = [
    "AuditDeliverable",
    "BeachheadAuditGenerator",
    "CareerMatch",
    "CompanyIntelligenceRegistry",
    "CompanyRecord",
    "CustomerCategory",
    "CustomerTaxonomy",
    "GlobalOpportunityEngine",
    "OpportunityScorer",
    "OpportunityType",
    "RegistrySource",
    "RevenueModel",
    "RevenueModelCatalogue",
    "ScoredOpportunity",
    "StartupDeal",
    "TenderViability",
]
