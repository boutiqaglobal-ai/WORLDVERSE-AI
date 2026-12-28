from datetime import datetime, timezone
from pathlib import Path
from contextlib import asynccontextmanager
import sqlite3
import uuid

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[2]
DB_PATH = ROOT / "worldverse.db"


@asynccontextmanager
async def lifespan(app: FastAPI):
    with db() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS jobs (id TEXT PRIMARY KEY, category TEXT NOT NULL, brief TEXT NOT NULL, target_world TEXT, status TEXT NOT NULL, created_at TEXT NOT NULL)"
        )
    yield


app = FastAPI(
    title="WORLDVERSE AI Platform API",
    version="0.1.0",
    description="Independent game and social universe foundation",
    lifespan=lifespan,
)

AGENTS = [
    {"id": "mastermind", "name": "العقل المدبر", "mission": "التخطيط والتنسيق ومراجعة نتائج الوكلاء", "status": "prototype"},
    {"id": "game-studio", "name": "وكيل مصنع الألعاب", "mission": "تحويل أفكار الألعاب إلى مواصفات ونماذج أولية", "status": "prototype"},
    {"id": "world-builder", "name": "وكيل بناء العوالم", "mission": "تصميم البيئات والخرائط والطقس والموارد", "status": "prototype"},
    {"id": "creature-lab", "name": "مختبر الكائنات", "mission": "تصميم سلوك الشخصيات والحيوانات والطيور والوحوش الخيالية", "status": "prototype"},
    {"id": "music-studio", "name": "استوديو الموسيقى", "mission": "تنظيم إنتاج موسيقى أصلية وتجارب صوتية", "status": "prototype"},
    {"id": "qa-security", "name": "وكيل الجودة والأمان", "mission": "الاختبارات واكتشاف الثغرات ومراجعة المحتوى", "status": "prototype"},
    {"id": "community", "name": "وكيل المجتمع", "mission": "دعم المجتمعات والتواصل وخدمة اللاعبين", "status": "prototype"},
    {"id": "economy", "name": "وكيل الاقتصاد", "mission": "تحليلات الاشتراكات والمشتريات والمكافآت المنضبطة", "status": "prototype"},
]

WORLDS = [
    {"id": "athran", "title": "أثران — الوادي الأول", "genre": "نجاة واستكشاف وخيال", "status": "prototype", "description": "لعبة أصلية ثنائية الأبعاد قابلة للتجربة، تدعم العربية والإنجليزية وجمع الموارد وصناعة الموقد ومرافقة المخلوق."},
    {"id": "frozen-frontier", "title": "الحدود المتجمدة", "genre": "نجاة واستكشاف", "status": "concept", "description": "نموذج أصلي لعالم ثلجي يتضمن الطقس والحرارة وجمع الموارد والحياة البرية."},
    {"id": "living-islands", "title": "الجزر الحية", "genre": "طبيعة وحياة مفتوحة", "status": "concept", "description": "جزر وغابات وطيور وحيوانات وبيئة تتغير مع الوقت."},
    {"id": "creator-universe", "title": "عوالم المبدعين", "genre": "Sandbox اجتماعي", "status": "planned", "description": "مساحات ينشئ فيها اللاعبون تجاربهم وألعابهم بعد بناء أدوات الإنشاء الآمنة."},
    {"id": "sound-city", "title": "مدينة الموسيقى", "genre": "موسيقى واجتماع", "status": "planned", "description": "استوديوهات وحفلات وتجارب موسيقية بمحتوى أصلي مرخص."},
]


class ContentJob(BaseModel):
    category: str = Field(min_length=2, max_length=40)
    brief: str = Field(min_length=5, max_length=1000)
    target_world: str | None = None


def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "project": "WORLDVERSE AI",
        "version": app.version,
        "utc": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/api/worlds")
def list_worlds():
    return {"items": WORLDS}


@app.get("/api/agents")
def list_agents():
    return {
        "items": AGENTS,
        "note": "Prototype registry only; agents are not yet autonomous AI services.",
    }


@app.post("/api/content-jobs", status_code=202)
def create_content_job(payload: ContentJob):
    job_id = str(uuid.uuid4())
    created = datetime.now(timezone.utc).isoformat()
    with db() as conn:
        conn.execute(
            "INSERT INTO jobs VALUES (?, ?, ?, ?, ?, ?)",
            (job_id, payload.category, payload.brief, payload.target_world, "queued_for_review", created),
        )
    return {
        "id": job_id,
        "status": "queued_for_review",
        "message": "تم تسجيل طلب المحتوى. لم يتم توليد أو نشر أي محتوى تلقائياً.",
    }


@app.get("/api/content-jobs/{job_id}")
def get_content_job(job_id: str):
    with db() as conn:
        row = conn.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Job not found")
    return dict(row)


@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():
    html = (ROOT / "frontend" / "index.html").read_text(encoding="utf-8")
    return HTMLResponse(html)


@app.get("/games/athran/", response_class=HTMLResponse)
def athran_game():
    game = ROOT / "games" / "athran" / "index.html"
    if not game.exists():
        raise HTTPException(status_code=404, detail="ATHRAN prototype not found")
    return HTMLResponse(game.read_text(encoding="utf-8"))
