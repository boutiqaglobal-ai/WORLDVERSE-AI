# ATHRAN: WORLDS AWAKEN
## Game 01 — Valley of First Light / الوادي الأول

### Identity
ATHRAN is an original exploration-and-survival fantasy game inside WORLDVERSE AI. Its identity is a living wilderness, luminous Dawn Shards, a native valley guardian, and field expeditions. It is not a reskin of another game.

### Current playable vertical slice
- Single-file HTML5 Canvas game served by the FastAPI backend at `/games/athran/`.
- Arabic and English interface with RTL/LTR switching.
- Keyboard (arrows/WASD), touch D-pad, and on-screen interaction.
- Top-down valley map with original procedural-style drawn scenery and resource nodes.
- Player movement, health, warmth, wood, Dawn Shards, XP and levels.
- Gatherable trees and crystals; crafting a campfire; warmth/health recovery.
- A neutral guardian creature; proximity bonding and companion-follow behavior.
- Quest checklist derived from player progress.
- Local browser save/restore via localStorage and reset confirmation.
- No account system, cloud saves, server-authoritative multiplayer, purchases, cash rewards, or connected generative AI.

### Core loop
Explore → approach a resource → interact/gather → earn XP → craft a campfire → manage warmth → bond with the guardian → complete valley objectives.

### Player controls
- Desktop: arrows or WASD to move; Space to interact.
- Mobile: on-screen directional pad; Interact button.
- Craft: spend 5 wood for a campfire.
- Rest: recover only when close to the campfire.

### Original setting
The Valley of First Light awakened after a long planetary silence. The explorer discovers luminous Dawn Shards and meets a cautious native guardian. The first expedition teaches exploration, resource gathering, warmth management, crafting, and companionship.

### Design pillars
1. Distinct regions with their own ecology, hazards, resources, and visual identity.
2. Creatures with readable behaviors, needs, trust, and non-combat roles.
3. Player-authored progression through exploration, crafting, and discovery.
4. Bilingual accessibility from the first playable build.
5. Safe, fair economy: no wagering or paid chance-based rewards.

### Roadmap
1. **Current slice:** movement, gathering, warmth, campfire, bonding, quests, bilingual UI, local save.
2. **Next:** inventory UI, recipe book, resource respawn rules, more creature states, second biome, sound and accessibility settings.
3. **Progression:** character customization, equipment slots, rarity, skill trees, crafting stations, NPC dialogue, quest chains and boss encounters.
4. **Production game:** migrate to a dedicated engine (Godot or Unity after a performance/art-pipeline decision), add 3D environments, animation, input abstraction and device profiling.
5. **Online services:** account identity, authoritative game server, persistence, matchmaking, chat safety, moderation, telemetry and anti-cheat threat model.
6. **Release readiness:** QA matrix, privacy and terms, age rating, localization review, accessibility, crash reporting, backups, deployment and incident response.

### Acceptance checklist for current slice
- [ ] Opens through `/games/athran/` with the backend running.
- [ ] Arabic and English toggle updates text direction and labels.
- [ ] Player moves with keyboard and touch controls.
- [ ] Trees and shards can be collected once each.
- [ ] Campfire requires 5 wood and enables recovery nearby.
- [ ] Guardian can be bonded and follows the player.
- [ ] Quest checklist reflects progress.
- [ ] Save survives refresh in the same browser.
- [ ] Reset starts a fresh local run.

### Intellectual property
All game names, lore, characters, creature designs, maps, UI, text, code, and art must be original or properly licensed. Existing titles may inform high-level genre research only. Never copy protected art, assets, dialogue, distinctive UI, or characters.
