# ATHRAN Playtest Notes

## How to launch
From the repository root:
```bash
cd backend
python -m venv .venv
# activate the environment
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/games/athran/`.

## Test scenarios
1. Load the page; confirm Arabic labels and right-to-left layout.
2. Switch to English; confirm English labels and left-to-right layout.
3. Move with arrows/WASD, then test the touch D-pad on a phone.
4. Collect trees and Dawn Shards; each node should disappear after collection.
5. Collect at least five wood, craft a campfire, approach it and rest.
6. Approach the valley guardian and interact; confirm bond increases and it follows.
7. Refresh; confirm local progress is restored.
8. Use New Game; confirm a fresh state after confirmation.

## Known limitations
- This is an early 2D browser prototype, not a finished 3D commercial game.
- Save data is local to one browser/device and can be cleared by browser storage cleanup.
- No login, cloud persistence, multiplayer, chat, matchmaking, server validation, anti-cheat, payments, or live AI agents.
- Art is currently drawn with Canvas primitives; final art, animation, audio, and performance profiling remain.
- Test scenarios are a manual checklist; they are not a claim that all scenarios have passed.
