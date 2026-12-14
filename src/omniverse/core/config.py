import json
import logging
from functools import lru_cache
from typing import Any

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

logger = logging.getLogger(__name__)

class OmniverseSettings(BaseSettings):
    app_name: str = "CASHFLOW INFINITY: OMNIVERSE"
    version: str = "1.0.0"
    env: str = Field(default="development", description="development, staging, or production")
    db_url: str = Field(default="sqlite:///./data/omniverse.db", description="Database connection URL")
    allowed_hosts: list[str] | str = Field(
        default=["127.0.0.1", "localhost", "testserver"],
        description="Allowed host headers for TrustedHostMiddleware",
    )

    @field_validator("allowed_hosts", mode="after")
    @classmethod
    def parse_allowed_hosts(cls, v: Any) -> list[str]:
        if isinstance(v, str):
            v = v.strip()
            if v.startswith("[") and v.endswith("]"):
                try:
                    parsed = json.loads(v)
                    if isinstance(parsed, list):
                        return [str(item).strip() for item in parsed]
                except (json.JSONDecodeError, TypeError, ValueError) as exc:
                    logger.debug("Invalid JSON for allowed_hosts, falling back to CSV: %s", exc)
            return [h.strip() for h in v.split(",") if h.strip()]
        return list(v)
    
    # Financial & Safety Governors
    safety_budget_daily_usd: float = Field(default=50.0, description="Max autonomous daily spending ceiling")
    strict_approval_required: bool = Field(default=True, description="Strict human-in-the-loop gate for external money movement")
    primary_market: str = "Bengaluru, India"
    currency: str = "INR"

    # Webhook Gateway Secrets (TM-004)
    stripe_webhook_secret: str = Field(default="whsec_mock", description="Stripe Webhook Signing Secret")
    razorpay_key_secret: str = Field(default="rzp_sec_mock", description="Razorpay Webhook Key Secret")
    rtgs_webhook_secret: str = Field(default="rtgs_sec_mock", description="RTGS Webhook HMAC Secret")

    # Infisical Secrets & KMS Integration
    infisical_enabled: bool = Field(default=False, description="Enable live Infisical secret hydration")
    infisical_site_url: str = Field(default="http://localhost:8080", description="Infisical server base URL")
    infisical_project_slug: str = Field(default="omniverse", description="Infisical project slug")
    infisical_env: str = Field(default="dev", description="Infisical environment slug (dev, staging, prod)")
    infisical_secret_path: str = Field(default="/", description="Infisical secret folder path")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    def hydrate_from_infisical(self, client: Any | None = None) -> dict[str, Any]:
        """Attempt non-blocking secret hydration from Infisical into settings fields."""
        from omniverse.core.secrets import (
            InfisicalClient,
            InfisicalConfig,
            InfisicalError,
        )

        if client is None:
            cfg = InfisicalConfig(
                site_url=self.infisical_site_url,
                project_slug=self.infisical_project_slug,
                environment=self.infisical_env,
                secret_path=self.infisical_secret_path,
            )
            client = InfisicalClient(cfg)

        if not client.config.is_configured:
            return {"hydrated": False, "reason": "infisical_credentials_not_configured", "updated_keys": []}

        key_map = {
            "STRIPE_WEBHOOK_SECRET": "stripe_webhook_secret",
            "RAZORPAY_KEY_SECRET": "razorpay_key_secret",
            "RTGS_WEBHOOK_SECRET": "rtgs_webhook_secret",
        }
        updated: list[str] = []
        try:
            secrets = client.list_secrets()
        except InfisicalError as exc:
            return {"hydrated": False, "reason": str(exc), "updated_keys": []}

        by_key = {str(item.get("secretKey", "")): item.get("secretValue") for item in secrets}
        for remote_key, attr_name in key_map.items():
            val = by_key.get(remote_key)
            if val is not None and str(val).strip():
                setattr(self, attr_name, str(val))
                updated.append(remote_key)
        return {"hydrated": True, "updated_keys": updated}

@lru_cache
def get_settings() -> OmniverseSettings:
    return OmniverseSettings()
