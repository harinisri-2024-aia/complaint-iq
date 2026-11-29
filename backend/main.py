import os, io, csv, hmac, hashlib, json, time, base64
from datetime import datetime
from collections import Counter
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy import create_engine, Column, Integer, String, Text, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
import nlp
SECRET = os.getenv("SECRET_KEY", "dev-secret").encode()
engine = create_engine(os.getenv("DATABASE_URL", "sqlite:///./complaintiq.db"), connect_args={"check_same_thread": False})
S = sessionmaker(bind=engine); Base = declarative_base()
class User(Base):
    __tablename__ = "users"; id = Column(Integer, primary_key=True); email = Column(String, unique=True); pw = Column(String)
class Case(Base):
    __tablename__ = "cases"; id = Column(Integer, primary_key=True)
    masked_text = Column(Text); headline = Column(String); summary = Column(Text); product = Column(String)
    priority = Column(String, index=True); department = Column(String); status = Column(String, default="open")
    sentiment = Column(Float); is_demo = Column(Integer, default=0); created = Column(DateTime, default=datetime.utcnow)
    analysis = Column(Text)  # JSON explainability payload (masked content only)
Base.metadata.create_all(engine)
app = FastAPI(title="ComplaintIQ API")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["*"], allow_headers=["*"])
def db():
    s = S()
    try: yield s
    finally: s.close()
def hpw(p): return hashlib.pbkdf2_hmac("sha256", p.encode(), SECRET, 120000).hex()
def mk(uid): b = f"{uid}:{int(time.time())+86400}"; return base64.b64encode(b.encode()).decode() + "." + hmac.new(SECRET, b.encode(), "sha256").hexdigest()
def me(authorization: str = Header(None), s=Depends(db)):
    try:
        b64, sig = authorization.split(" ")[1].split("."); b = base64.b64decode(b64).decode()
        if not hmac.compare_digest(sig, hmac.new(SECRET, b.encode(), "sha256").hexdigest()) or int(b.split(":")[1]) < time.time(): raise ValueError
        return s.get(User, int(b.split(":")[0]))
    except Exception: raise HTTPException(401, "Sign in required")
class Cred(BaseModel): email: EmailStr; password: str = Field(min_length=8)
@app.post("/api/auth/register")
def register(c: Cred, s=Depends(db)):
    if s.query(User).filter_by(email=c.email).first(): raise HTTPException(409, "Email already registered")
    u = User(email=c.email, pw=hpw(c.password)); s.add(u); s.commit(); return {"token": mk(u.id)}
@app.post("/api/auth/login")
def login(c: Cred, s=Depends(db)):
    u = s.query(User).filter_by(email=c.email, pw=hpw(c.password)).first()
    if not u: raise HTTPException(401, "Wrong email or password")
    return {"token": mk(u.id)}
def save(s, raw, demo=0):
    a = nlp.analyze(raw)  # masking happens before anything is stored
    c = Case(masked_text=a["masked_text"], headline=a["headline"], summary=a["summary"], product=a["product"]["label"],
             priority=a["priority"], department=a["department"], sentiment=a["sentiment"], is_demo=demo, analysis=json.dumps(a))
    s.add(c); s.commit(); return c
class In(BaseModel): text: str = Field(min_length=20, max_length=8000)
@app.post("/api/complaints")
def submit(i: In, s=Depends(db), u=Depends(me)):
    c = save(s, i.text); return {"id": c.id, **json.loads(c.analysis)}
@app.post("/api/complaints/upload")
async def upload(f: UploadFile = File(...), s=Depends(db), u=Depends(me)):
    rows = list(csv.DictReader(io.StringIO((await f.read()).decode("utf-8", "ignore"))))
    col = next((k for k in (rows[0] if rows else {}) if k.lower() in ("text", "complaint", "consumer complaint narrative")), None)
    if not col: raise HTTPException(400, "CSV needs a 'text', 'complaint' or 'Consumer complaint narrative' column")
    n = 0
    for r in rows:
        if r[col] and len(r[col]) >= 20: save(s, r[col]); n += 1
    return {"imported": n, "skipped": len(rows) - n}
@app.post("/api/demo")
def demo(s=Depends(db), u=Depends(me)):
    for t in ["My card 4111 1111 1111 1111 was used for unauthorized purchases. I did not authorize this, it is fraud. Call me at 555-123-4567 urgently.",
              "I lost my job and cannot pay my mortgage. The servicer keeps adding fees and I am worried about eviction.",
              "The collector is rude and calls daily about a debt that is not mine. This is unacceptable.",
              "My credit report shows a late payment that I never missed. Please fix my score."]: save(s, t, 1)
    return {"ok": True}
@app.get("/api/cases")
def cases(q: str = "", priority: str = "", status: str = "", s=Depends(db), u=Depends(me)):
    qs = s.query(Case)
    if priority: qs = qs.filter_by(priority=priority)
    if status: qs = qs.filter_by(status=status)
    if q: qs = qs.filter(Case.masked_text.ilike(f"%{q}%"))
    return [{"id": c.id, "headline": c.headline, "product": c.product, "priority": c.priority, "department": c.department,
             "status": c.status, "demo": bool(c.is_demo), "created": c.created.isoformat(), "analysis": json.loads(c.analysis)}
            for c in qs.order_by(Case.id.desc()).limit(200)]
class St(BaseModel): status: str = Field(pattern="^(open|in_progress|resolved)$")
@app.patch("/api/cases/{cid}")
def upd(cid: int, b: St, s=Depends(db), u=Depends(me)):
    c = s.get(Case, cid)
    if not c: raise HTTPException(404, "Case not found")
    c.status = b.status; s.commit(); return {"ok": True}
@app.get("/api/dashboard")
def dash(s=Depends(db), u=Depends(me)):
    cs = s.query(Case).all(); words = Counter()
    for c in cs: words.update(w for w in nlp.re.findall(r"[a-z]{5,}", c.masked_text.lower()) if w not in {"which","would","about","their","there"})
    return {"total": len(cs), "priority": Counter(c.priority for c in cs), "product": Counter(c.product for c in cs),
            "monthly": Counter(c.created.strftime("%Y-%m") for c in cs), "keywords": words.most_common(10)}
@app.get("/api/model")
def model():
    p = os.path.join(os.path.dirname(__file__), "metrics_nb.json")
    return {"nb_trained": os.path.exists(p), "metrics": json.load(open(p)) if os.path.exists(p) else None,
            "bilstm": "planned: not implemented", "entity_tagger": "planned: not implemented"}
@app.post("/api/analyze")
def analyze_only(i: In, u=Depends(me)):
    return nlp.analyze(i.text)  # not stored; used by My NLP Lab demos
