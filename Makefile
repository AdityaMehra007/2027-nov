.PHONY: up down up-n8n lint test eval-ci orchestrate dev-api mcp goals-pack do-everything build-everything

up:
	docker compose up -d postgres redis

up-n8n:
	docker compose --profile n8n up -d postgres redis n8n

down:
	docker compose down

dev-api:
	python -u -m uvicorn omniverse.api.app:app --reload --port 8000

mcp:
	python -u -m omniverse.mcp.server

lint:
	python -u -m ruff check src/omniverse tests/test_omega_os_level10_engines.py tests/test_omega_atlas_goals_engine.py

test:
	python -u -m pytest tests/test_omega_os_level10_engines.py tests/test_omega_atlas_goals_engine.py tests/test_omega_atlas_apex_billion_and_workflows.py tests/test_omega_atlas_automations_suite.py -v

eval-ci:
	python -u -m omniverse.cli omega-atlas --evals --verify

goals-pack:
	python -u -m omniverse.cli omega-atlas --goals --export-career-pack

orchestrate:
	python -u scripts/antigravity_orchestrator.py

do-everything:
	python -u -m omniverse.cli do-everything

build-everything:
	python -u -m omniverse.cli build-everything --full --verify
