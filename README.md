# WORLDVERSE AI — Independent Game & Social Universe

> Working codename. This repository is independent from BOUTIQA GLOBAL.

An extensible foundation for a multiplayer game platform, user-created worlds, social features, music experiences, and AI-assisted content production.

## Current scope

This is a **starter foundation**, not a finished commercial game platform. It includes:
- FastAPI service with health, world catalogue, agent registry, and safe content-job endpoints.
- SQLite persistence for the initial prototype.
- A simple Arabic-first web landing/dashboard.
- Architecture, safety boundaries, and phased delivery plan.

It does not yet include a 3D game client, production multiplayer networking, live payments, real-money rewards, generative AI provider integration, moderation operations, or production hosting.

## Run locally

```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000` for the API and `http://127.0.0.1:8000/docs` for interactive API documentation. The dashboard is served at `/dashboard`.

## First vertical slice

The first playable milestone should be an original **ATHRAN: Worlds Awaken** browser-playable prototype: Valley of First Light, exploration, resource gathering, warmth management, a campfire, and a bondable valley creature. See `games/athran/index.html`. Multiplayer and user-generated worlds follow after the core loop is stable.

## Safety and governance

AI agents may propose and prepare content, code, tests, documentation, assets and updates. Production publishing, account sanctions, payments, cash-out, contracts, and other high-impact actions require explicit authorization and auditable controls. Do not implement wagering or chance-based paid rewards.

See `docs/ARCHITECTURE.md`, `docs/ROADMAP.md`, and `docs/AGENT_GOVERNANCE.md`.
