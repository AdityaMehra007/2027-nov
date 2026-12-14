#!/usr/bin/env python3
"""Infisical <-> Omniverse Secrets, PKI & KMS Bridge.

Inspects the local cloned Infisical repository, checks live Infisical server
health, audits `.env.example` secret hygiene, and lists redacted secrets via
Universal Auth.
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (OSError, ValueError) as exc:
        logging.getLogger(__name__).debug("stdout reconfigure skipped: %s", exc)

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from omniverse.core.secrets import (
    InfisicalClient,
    InfisicalError,
    OmniverseSecretVault,
)

INFISICAL_DIR = BASE_DIR / "infisical"


def get_bridge_status() -> dict[str, Any]:
    """Collect local repository, launcher, and live server status for Infisical."""
    client = InfisicalClient()
    vault = OmniverseSecretVault(client=client)
    live_status = client.check_status()

    compose_prod = INFISICAL_DIR / "docker-compose.prod.yml"
    env_example = BASE_DIR / ".env.example"
    hygiene = vault.audit_env_hygiene(env_example, BASE_DIR / ".env") if env_example.is_file() else None

    return {
        "repo_cloned": INFISICAL_DIR.is_dir(),
        "repo_path": str(INFISICAL_DIR),
        "compose_prod_present": compose_prod.is_file(),
        "backend_present": (INFISICAL_DIR / "backend").is_dir(),
        "frontend_present": (INFISICAL_DIR / "frontend").is_dir(),
        "live_server": live_status,
        "env_hygiene_summary": (
            {
                "total_keys": hygiene["total_keys"],
                "configured_count": hygiene["configured_count"],
                "placeholder_or_empty_count": hygiene["placeholder_or_empty_count"],
            }
            if hygiene
            else None
        ),
    }


def print_status(status: dict[str, Any]) -> None:
    """Print a human-readable telemetry summary for Infisical <-> OMNIVERSE."""
    print("=" * 68)
    print("  INFISICAL SECRETS & KMS - OMNIVERSE BRIDGE STATUS")
    print("=" * 68)
    print(f" Cloned Repo:         {'PRESENT' if status['repo_cloned'] else 'MISSING'} ({status['repo_path']})")
    print(f" Upstream Compose:    {'PRESENT' if status['compose_prod_present'] else 'MISSING'}")
    live = status["live_server"]
    state = "ONLINE" if live.get("online") else "OFFLINE (Self-hosted compose available)"
    print(f" Live Infisical API:  {state} [{live.get('site_url')}]")
    print(f" Universal Auth:      {'CONFIGURED' if live.get('configured') else 'NOT CONFIGURED'}")
    hyg = status.get("env_hygiene_summary")
    if hyg:
        print(
            f" .env.example Audit:  {hyg['configured_count']}/{hyg['total_keys']} configured "
            f"({hyg['placeholder_or_empty_count']} placeholders)"
        )
    print("=" * 68)


def main() -> None:
    parser = argparse.ArgumentParser(description="Infisical <-> OMNIVERSE Bridge CLI")
    parser.add_argument("--status", action="store_true", help="Show Infisical repo and server status")
    parser.add_argument("--audit-env", action="store_true", help="Audit .env.example secret hygiene (redacted)")
    parser.add_argument("--list-secrets", action="store_true", help="List redacted secrets from live Infisical")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    vault = OmniverseSecretVault()

    if args.audit_env:
        res = vault.audit_env_hygiene(BASE_DIR / ".env.example", BASE_DIR / ".env")
        print(json.dumps(res, indent=2))
        return

    if args.list_secrets:
        try:
            items = vault.list_redacted_secrets()
            print(json.dumps({"total": len(items), "secrets": items}, indent=2))
        except InfisicalError as exc:
            print(json.dumps({"error": str(exc)}, indent=2))
            sys.exit(1)
        return

    status = get_bridge_status()
    if args.json:
        print(json.dumps(status, indent=2))
    else:
        print_status(status)


if __name__ == "__main__":
    main()
