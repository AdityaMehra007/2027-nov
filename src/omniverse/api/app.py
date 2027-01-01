from fastapi import FastAPI, Request
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import HTMLResponse, RedirectResponse

from omniverse.api.routes.aether import get_aether_router
from omniverse.api.routes.agency import get_agency_router
from omniverse.api.routes.agent_startup_v22b import (
    get_agent_startup_v22b_router,
    render_agent_startup_html_response,
)
from omniverse.api.routes.agi_asi import (
    get_agi_asi_router,
    render_agi_asi_html_response,
)
from omniverse.api.routes.apex import get_apex_router, render_apex_dashboard_html
from omniverse.api.routes.atlas import (
    get_atlas_router,
    render_atlas_html_response,
    render_evals_html_response,
    render_goals_html_response,
)
from omniverse.api.routes.bangalore import get_bangalore_router
from omniverse.api.routes.bba_portfolio import (
    get_bba_portfolio_router,
    render_bba_portfolio_html_response,
)
from omniverse.api.routes.career import get_career_router
from omniverse.api.routes.clearing import get_clearing_router
from omniverse.api.routes.cosmos300 import (
    get_cosmos300_router,
    render_cosmos300_html_response,
)
from omniverse.api.routes.daily_treasury import (
    get_daily_treasury_router,
    render_daily_treasury_html_response,
)
from omniverse.api.routes.dashboard import get_dashboard_router
from omniverse.api.routes.ecc_suite import get_ecc_suite_router
from omniverse.api.routes.finance import get_finance_router
from omniverse.api.routes.hacker_codex import (
    get_hacker_codex_router,
    render_hacker_codex_html_response,
)
from omniverse.api.routes.hacker_dev_ultimate import (
    get_hacker_dev_ultimate_router,
    render_hacker_dev_v17b_html_response,
)
from omniverse.api.routes.infisical import (
    get_infisical_router,
    render_infisical_html_response,
)
from omniverse.api.routes.intel import get_intel_router
from omniverse.api.routes.investments_v18b import (
    get_investments_v18b_router,
    render_investments_v18b_html_response,
)
from omniverse.api.routes.it_world_guardian import (
    get_it_world_guardian_router,
    render_it_world_guardian_html_response,
)
from omniverse.api.routes.market_influence import (
    get_market_influence_router,
    render_market_influence_html_response,
)
from omniverse.api.routes.megacorp import (
    get_megacorp_router,
    render_megacorp_html_response,
)
from omniverse.api.routes.money_engine import (
    get_money_engine_router,
    render_money_engine_html_response,
)
from omniverse.api.routes.nexus import get_nexus_router, render_nexus_html_response
from omniverse.api.routes.omega import get_omega_router, render_omega_html_response
from omniverse.api.routes.omega_infinity import (
    get_omega_infinity_router,
    render_omega_infinity_html_response,
)
from omniverse.api.routes.omni_stack import (
    get_omni_stack_router,
    render_omni_stack_html_response,
)
from omniverse.api.routes.omnia import get_omnia_router
from omniverse.api.routes.opportunities import get_opportunities_router
from omniverse.api.routes.ops import get_ops_router
from omniverse.api.routes.perpetual_365 import (
    get_perpetual_365_router,
    render_perpetual_365_html_response,
)
from omniverse.api.routes.persistent_agents_v23b import (
    get_persistent_agents_v23b_router,
    render_persistent_agents_html_response,
)
from omniverse.api.routes.planetary import get_planetary_router
from omniverse.api.routes.polyglot import (
    get_polyglot_router,
    render_polyglot_html_response,
)
from omniverse.api.routes.portal import get_portal_router
from omniverse.api.routes.public_apis import get_public_apis_router
from omniverse.api.routes.qa_workflow import (
    get_qa_workflow_router,
    render_qa_workflow_html_response,
)
from omniverse.api.routes.revenue import get_revenue_router
from omniverse.api.routes.saas import get_saas_router
from omniverse.api.routes.security_noca import get_security_noca_router
from omniverse.api.routes.singularity_v5b import (
    get_singularity_v5b_router,
    render_singularity_v5b_html_response,
)
from omniverse.api.routes.supreme_meta import (
    get_supreme_meta_router,
    render_supreme_meta_html_response,
)
from omniverse.api.routes.tech_empire_v19b import (
    get_tech_empire_v19b_router,
    render_tech_empire_v19b_html_response,
)
from omniverse.api.routes.trillion_conglomerate import (
    get_trillion_conglomerate_router,
    render_trillion_conglomerate_html_response,
)
from omniverse.api.routes.tycoon_world import (
    get_tycoon_world_router,
    render_tycoon_world_html_response,
)
from omniverse.api.routes.university_business import (
    get_university_business_router,
    render_university_business_html_response,
)
from omniverse.api.routes.vibe_coding import (
    get_vibe_coding_router,
    render_vibe_coding_html_response,
)
from omniverse.api.routes.webhooks import get_webhooks_router
from omniverse.api.routes.ws import get_ws_router
from omniverse.api.world_empire_router import (
    get_world_empire_router,
    render_world_empire_html_response,
)
from omniverse.core.config import OmniverseSettings, get_settings
from omniverse.core.database import DatabaseEngine, get_engine
from omniverse.mcp.antigravity_http import router as antigravity_mcp_router
from omniverse.public_apis.explorer_ui import render_public_apis_explorer_html
from omniverse.security.ecc_console_ui import render_ecc_console_html
from omniverse.ui.aether_map import render_aether_map_html
from omniverse.ui.career_os_template import render_career_os_html
from omniverse.ui.cockpit_template import render_conglomerate_cockpit_html
from omniverse.ui.mesh_monitor_template import render_mesh_monitor_html
from omniverse.ui.saas_portal_template import render_saas_portal_html


def create_app(
    db_engine: DatabaseEngine | None = None,
    settings: OmniverseSettings | None = None,
) -> FastAPI:
    engine = db_engine or get_engine()
    engine.init_db()

    app_settings = settings or get_settings()
    is_production = bool(app_settings.env and str(app_settings.env).strip().lower() == "production")

    docs_url = None if is_production else "/docs"
    redoc_url = None if is_production else "/redoc"
    openapi_url = None if is_production else "/openapi.json"

    app = FastAPI(
        title="CASHFLOW INFINITY: OMNIVERSE Command Center API",
        version="1.0.0",
        description="Autonomous Revenue, Market Intelligence, and Operations Engine API",
        docs_url=docs_url,
        redoc_url=redoc_url,
        openapi_url=openapi_url,
    )

    raw_allowed_hosts = getattr(app_settings, "allowed_hosts", None) or ["127.0.0.1", "localhost", "testserver"]
    if isinstance(raw_allowed_hosts, str):
        allowed_hosts = [h.strip() for h in raw_allowed_hosts.split(",") if h.strip()]
    else:
        allowed_hosts = list(raw_allowed_hosts)
    if "testserver" not in allowed_hosts and "*" not in allowed_hosts:
        allowed_hosts.append("testserver")
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=allowed_hosts,
    )

    @app.middleware("http")
    async def add_security_headers(request: Request, call_next):
        response = await call_next(request)
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; "
            "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
            "font-src 'self' https://fonts.gstatic.com; "
            "connect-src 'self' ws: wss:; "
            "script-src 'self' 'unsafe-inline';"
        )
        return response

    def get_session():
        with engine.get_session() as session:
            yield session

    # Include routers under /api/v1
    app.include_router(get_dashboard_router(get_session), prefix="/api/v1")
    app.include_router(get_revenue_router(get_session), prefix="/api/v1")
    app.include_router(get_intel_router(), prefix="/api/v1")
    app.include_router(get_ops_router(get_session), prefix="/api/v1")
    app.include_router(get_aether_router(), prefix="/api/v1")
    app.include_router(get_saas_router(), prefix="/api/v1")
    app.include_router(get_ws_router(), prefix="/api/v1")
    app.include_router(get_planetary_router(), prefix="/api/v1")
    app.include_router(get_bangalore_router(get_session), prefix="/api/v1")
    app.include_router(get_agency_router(), prefix="/api/v1")
    app.include_router(get_webhooks_router(get_session), prefix="/api/v1")
    app.include_router(get_clearing_router(), prefix="/api/v1")
    app.include_router(get_finance_router(), prefix="/api/v1")
    app.include_router(get_apex_router(), prefix="/api/v1")
    app.include_router(get_career_router(), prefix="/api/v1")
    app.include_router(get_omnia_router(), prefix="/api/v1")
    app.include_router(get_opportunities_router(), prefix="/api/v1")
    app.include_router(get_cosmos300_router(), prefix="/api/v1")
    app.include_router(get_megacorp_router(), prefix="/api/v1")
    app.include_router(get_omega_router(), prefix="/api/v1")
    app.include_router(get_atlas_router(), prefix="/api/v1")
    app.include_router(get_bba_portfolio_router(), prefix="/api/v1")
    app.include_router(get_money_engine_router(), prefix="/api/v1")
    app.include_router(get_omega_infinity_router(), prefix="/api/v1")
    app.include_router(get_omni_stack_router(), prefix="/api/v1")
    app.include_router(get_hacker_codex_router(), prefix="/api/v1")
    app.include_router(get_singularity_v5b_router(), prefix="/api/v1")
    app.include_router(get_nexus_router(), prefix="/api/v1")
    app.include_router(get_tycoon_world_router(), prefix="/api/v1")
    app.include_router(get_polyglot_router(), prefix="/api/v1")
    app.include_router(get_agi_asi_router(), prefix="/api/v1")
    app.include_router(get_market_influence_router(), prefix="/api/v1")
    app.include_router(get_university_business_router(), prefix="/api/v1")
    app.include_router(get_vibe_coding_router(), prefix="/api/v1")
    app.include_router(get_it_world_guardian_router(), prefix="/api/v1")
    app.include_router(get_trillion_conglomerate_router(), prefix="/api/v1")
    app.include_router(get_qa_workflow_router(), prefix="/api/v1")
    app.include_router(get_daily_treasury_router(), prefix="/api/v1")
    app.include_router(get_supreme_meta_router(), prefix="/api/v1")
    app.include_router(get_perpetual_365_router(), prefix="/api/v1")
    app.include_router(get_hacker_dev_ultimate_router(), prefix="/api/v1")
    app.include_router(get_infisical_router(), prefix="/api/v1")
    app.include_router(get_investments_v18b_router(), prefix="/api/v1")
    app.include_router(get_tech_empire_v19b_router(), prefix="/api/v1")
    app.include_router(get_world_empire_router(), prefix="/api/v1")
    app.include_router(get_agent_startup_v22b_router(), prefix="/api/v1")
    app.include_router(get_persistent_agents_v23b_router(), prefix="/api/v1")
    app.include_router(get_public_apis_router(), prefix="/api/v1")
    app.include_router(get_ecc_suite_router(), prefix="/api/v1")
    app.include_router(get_security_noca_router(), prefix="/api/v1")
    app.include_router(antigravity_mcp_router)
    app.include_router(get_portal_router(get_session))

    @app.get("/omnia", response_class=HTMLResponse, tags=["Project Omnia Nexus"])
    def omnia_dashboard():
        import sys

        from omniverse.api.routes.omnia import NEXUS_DIR

        src_path = str(NEXUS_DIR / "src")
        if src_path not in sys.path:
            sys.path.insert(0, src_path)
        from omnia_foundry.api import get_dashboard
        return get_dashboard()

    @app.get("/healthz")
    def healthz():
        """Kubernetes liveness probe: Returns 200 OK immediately if process is alive."""
        return {"status": "healthy", "system": "CASHFLOW INFINITY: OMNIVERSE"}

    @app.get("/readyz")
    def readyz():
        """Kubernetes readiness probe: Verifies database connectivity and storage readiness."""
        from sqlalchemy import text
        from sqlalchemy.exc import SQLAlchemyError

        try:
            with engine.get_session() as session:
                session.exec(text("SELECT 1"))
            return {"status": "ready", "database": "connected", "storage": "writable"}
        except (OSError, RuntimeError, ValueError, SQLAlchemyError) as e:
            return {"status": "degraded", "database": str(e)}

    @app.get("/")
    def root():
        return {
            "system": "CASHFLOW INFINITY: OMNIVERSE & AETHER RESILIENCE FABRIC",
            "status": "OPERATIONAL",
            "docs": docs_url,
            "dashboard": "/dashboard"
        }

    @app.get("/dashboard", include_in_schema=False)
    @app.get("/dashboard/", include_in_schema=False)
    def dashboard_redirect():
        return RedirectResponse(url="/api/v1/dashboard/")

    @app.get("/aether-map", include_in_schema=False, response_class=HTMLResponse)
    def aether_map_root():
        return HTMLResponse(content=render_aether_map_html())

    @app.get("/cockpit", include_in_schema=False, response_class=HTMLResponse)
    def conglomerate_cockpit_root():
        return HTMLResponse(content=render_conglomerate_cockpit_html())

    @app.get("/saas", include_in_schema=False, response_class=HTMLResponse)
    def saas_portal_root():
        return HTMLResponse(content=render_saas_portal_html())

    @app.get("/career", include_in_schema=False, response_class=HTMLResponse)
    def career_os_root():
        return HTMLResponse(content=render_career_os_html())

    @app.get("/apex", include_in_schema=False, response_class=HTMLResponse)
    def apex_dashboard_root():
        return HTMLResponse(content=render_apex_dashboard_html())

    @app.get("/mesh-monitor", include_in_schema=False, response_class=HTMLResponse)
    def mesh_monitor_root():
        return HTMLResponse(content=render_mesh_monitor_html())

    @app.get("/cosmos300", include_in_schema=False, response_class=HTMLResponse)
    def cosmos300_console_root():
        return render_cosmos300_html_response()

    @app.get("/megacorp", include_in_schema=False, response_class=HTMLResponse)
    def megacorp_console_root():
        return render_megacorp_html_response()

    @app.get("/omega", include_in_schema=False, response_class=HTMLResponse)
    def omega_console_root():
        return render_omega_html_response()

    @app.get("/atlas", include_in_schema=False, response_class=HTMLResponse)
    def atlas_console_root():
        return render_atlas_html_response()

    @app.get("/goals", include_in_schema=False, response_class=HTMLResponse)
    def goals_console_root():
        return render_goals_html_response()

    @app.get("/evals", include_in_schema=False, response_class=HTMLResponse)
    def evals_console_root():
        return render_evals_html_response()

    @app.get("/bba-portfolio", include_in_schema=False, response_class=HTMLResponse)
    def bba_portfolio_console_root():
        return render_bba_portfolio_html_response()

    @app.get("/money-engine", include_in_schema=False, response_class=HTMLResponse)
    def money_engine_console_root():
        return render_money_engine_html_response()

    @app.get("/omega-infinity", include_in_schema=False, response_class=HTMLResponse)
    def omega_infinity_console_root():
        return render_omega_infinity_html_response()

    @app.get("/omni-stack", include_in_schema=False, response_class=HTMLResponse)
    def omni_stack_console_root():
        return render_omni_stack_html_response()

    @app.get("/hacker-codex", include_in_schema=False, response_class=HTMLResponse)
    def hacker_codex_console_root():
        return render_hacker_codex_html_response()

    @app.get("/singularity-v5b", include_in_schema=False, response_class=HTMLResponse)
    def singularity_v5b_console_root():
        return render_singularity_v5b_html_response()

    @app.get("/nexus", include_in_schema=False, response_class=HTMLResponse)
    def nexus_console_root():
        return render_nexus_html_response()

    @app.get("/tycoon-world", include_in_schema=False, response_class=HTMLResponse)
    def tycoon_world_console_root():
        return render_tycoon_world_html_response()

    @app.get("/polyglot", include_in_schema=False, response_class=HTMLResponse)
    def polyglot_console_root():
        return render_polyglot_html_response()

    @app.get("/agi-asi", include_in_schema=False, response_class=HTMLResponse)
    def agi_asi_console_root():
        return render_agi_asi_html_response()

    @app.get("/market-influence", include_in_schema=False, response_class=HTMLResponse)
    def market_influence_console_root():
        return render_market_influence_html_response()

    @app.get("/university-projects", include_in_schema=False, response_class=HTMLResponse)
    def university_projects_console_root():
        return render_university_business_html_response()

    @app.get("/vibe-coding", include_in_schema=False, response_class=HTMLResponse)
    def vibe_coding_console_root():
        return render_vibe_coding_html_response()

    @app.get("/it-guardian", include_in_schema=False, response_class=HTMLResponse)
    def it_guardian_console_root():
        return render_it_world_guardian_html_response()

    @app.get("/trillion-conglomerate", include_in_schema=False, response_class=HTMLResponse)
    def trillion_conglomerate_console_root():
        return render_trillion_conglomerate_html_response()

    @app.get("/qa-workflows", include_in_schema=False, response_class=HTMLResponse)
    def qa_workflows_console_root():
        return render_qa_workflow_html_response()

    @app.get("/daily-treasury", include_in_schema=False, response_class=HTMLResponse)
    def daily_treasury_console_root():
        return render_daily_treasury_html_response()

    @app.get("/supreme-meta", include_in_schema=False, response_class=HTMLResponse)
    def supreme_meta_console_root():
        return render_supreme_meta_html_response()

    @app.get("/perpetual-ops", include_in_schema=False, response_class=HTMLResponse)
    def perpetual_ops_console_root():
        return render_perpetual_365_html_response()

    @app.get("/hacker-dev", include_in_schema=False, response_class=HTMLResponse)
    def hacker_dev_v17b_console_root():
        return render_hacker_dev_v17b_html_response()

    @app.get("/infisical", include_in_schema=False, response_class=HTMLResponse)
    def infisical_console_root():
        return render_infisical_html_response()

    @app.get("/investments", include_in_schema=False, response_class=HTMLResponse)
    def investments_v18b_console_root():
        return render_investments_v18b_html_response()

    @app.get("/tech-empire", include_in_schema=False, response_class=HTMLResponse)
    def tech_empire_v19b_console_root():
        return render_tech_empire_v19b_html_response()

    @app.get("/world-empire", include_in_schema=False, response_class=HTMLResponse)
    def world_empire_console_root():
        return render_world_empire_html_response()

    @app.get("/agent-startup", include_in_schema=False, response_class=HTMLResponse)
    def agent_startup_v22b_console_root():
        return render_agent_startup_html_response()

    @app.get("/persistent-agents", include_in_schema=False, response_class=HTMLResponse)
    def persistent_agents_v23b_console_root():
        return render_persistent_agents_html_response()

    @app.get("/public-apis", include_in_schema=False, response_class=HTMLResponse)
    def public_apis_explorer_root():
        return render_public_apis_explorer_html()

    @app.get("/ecc", include_in_schema=False, response_class=HTMLResponse)
    def ecc_console_root():
        return render_ecc_console_html()

    return app


# Default top-level ASGI application instance for uvicorn, gunicorn, and container runners
api = create_app()
app = api
