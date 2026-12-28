# Architecture

## Product areas
1. Game portal and identity: accounts, profiles, friends, parental controls, privacy settings.
2. Runtime worlds: independent game clients and authoritative multiplayer services.
3. Creator studio: world templates, visual scripting, asset pipeline, versioning, publishing review.
4. Living simulation: wildlife, birds, weather, seasons, resource cycles, NPC behavior.
5. Music and events: original/appropriately licensed audio, creator tools, virtual stages.
6. Economy: subscriptions and purchases first; creator payouts and player rewards only after legal, fraud, tax, age, and payment reviews.
7. AI orchestration: agent registry, task queue, tool permissions, evaluation, audit logs, rollback.

## Proposed technical direction
- API: Python + FastAPI for the initial control plane.
- Persistence: SQLite for local prototype; PostgreSQL for production.
- Game clients: evaluate Unreal Engine for high-fidelity worlds and Godot/Unity for lighter cross-platform experiences. Decide per title rather than forcing one engine for every genre.
- Realtime: authoritative dedicated game servers; WebSocket for social/control-plane realtime features; never trust client-submitted economy state.
- Assets: versioned object storage with provenance and license metadata.
- AI: provider-agnostic orchestration layer with bounded tools, evaluation sets, cost limits, and human approval gates.

## First playable slice
Frozen Frontier: a small original snowy survival map, temperature and weather simulation, resource gathering, basic crafting, wildlife behavior, save/load, and automated gameplay tests. Start single-player to validate the game loop before multiplayer scale.
