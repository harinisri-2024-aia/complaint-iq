import re, os, joblib
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
_v = SentimentIntensityAnalyzer()
PII = [("card", r"\b\d(?:[ -]?\d){12,15}\b"), ("email", r"[\w.+-]+@[\w-]+\.[\w.]+"),
       ("phone", r"(?<!\d)(?:\+?\d{1,3}[ -]?)?\(?\d{3}\)?[ -]?\d{3}[ -]?\d{4}(?!\d)"),
       ("id", r"\b\d{3}-\d{2}-\d{4}\b|\b[A-Z]{5}\d{4}[A-Z]\b")]
def mask_pii(t):
    found = []
    for name, rx in PII:
        t, n = re.subn(rx, f"[{name.upper()}]", t); 
        if n: found.append({"type": name, "count": n})
    return t, found
PRODUCT_RULES = {"Credit card": ["credit card","card","apr","statement"], "Mortgage": ["mortgage","escrow","foreclos"],
  "Debt collection": ["collector","debt","collection"], "Checking/savings": ["account","overdraft","deposit","atm"],
  "Loan": ["loan","emi","interest rate"], "Credit reporting": ["credit report","score","bureau"]}
FRAUD = ["unauthorized","scam","fraud","stolen","phishing","did not authorize","identity theft","hacked","otp","suspicious"]
HARD = ["can't pay","cannot pay","lost my job","unemployed","eviction","medical","hardship","behind on","no income"]
URG = ["urgent","immediately","asap","legal action","lawsuit","regulator","today"]
EMO = {"anger": ["angry","furious","outrage","unacceptable","ridiculous"], "fear": ["afraid","worried","scared","panic"],
       "sadness": ["devastated","hopeless","desperate","stressed"], "disgust": ["disgusting","rude","shameful"]}
NEG = {"not","no","never","n't"}
def _hits(t, words): return [w for w in words if w in t]
def emotions(t):
    toks = re.findall(r"[a-z']+", t); out = {}
    for e, ws in EMO.items():
        ev = []
        for i, tok in enumerate(toks):
            if tok in ws and not (i and toks[i-1] in NEG): ev.append(tok)
        if ev: out[e] = ev
    return out
def sentences(t): return [s.strip() for s in re.split(r"(?<=[.!?])\s+", t) if s.strip()]
def key_sentences(t, n=2):
    sc = lambda s: len(_hits(s.lower(), FRAUD+HARD+URG)) + abs(_v.polarity_scores(s)["compound"])
    return sorted(sentences(t), key=sc, reverse=True)[:n]
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model_nb.joblib")
def load_model(): return joblib.load(MODEL_PATH) if os.path.exists(MODEL_PATH) else None
def predict_product(t):
    m = load_model(); low = t.lower()
    if m:
        p = m["pipe"].predict_proba([t])[0]; i = p.argmax()
        vec, clf = m["pipe"].steps[0][1], m["pipe"].steps[1][1]
        vocab = vec.get_feature_names_out(); toks = set(re.findall(r"[a-z]+", low))
        top = sorted([(w, float(clf.feature_log_prob_[i][j])) for j, w in enumerate(vocab) if w in toks], key=lambda x: -x[1])[:5]
        return {"label": str(clf.classes_[i]), "confidence": round(float(p[i]), 3), "method": "CountVectorizer+MultinomialNB",
                "top_words": [w for w, _ in top]}
    best = max(PRODUCT_RULES, key=lambda k: len(_hits(low, PRODUCT_RULES[k])))
    ev = _hits(low, PRODUCT_RULES[best])
    return {"label": best if ev else "Other", "confidence": None, "method": "rule-based fallback (NB model not trained)", "top_words": ev}
def analyze(raw):
    text, pii = mask_pii(raw); low = text.lower()
    fraud, hard, urg = _hits(low, FRAUD), _hits(low, HARD), _hits(low, URG)
    comp = _v.polarity_scores(text)["compound"]; prod = predict_product(text)
    score, why = 0, []
    if fraud: score += 3; why.append(f"Fraud evidence: {fraud}")
    if hard: score += 2; why.append(f"Hardship evidence: {hard}")
    if urg: score += 1; why.append(f"Urgency evidence: {urg}")
    if comp <= -0.6: score += 1; why.append(f"VADER compound {comp} (strongly negative)")
    pr = "P1" if score >= 3 else "P2" if score >= 1 else "P3"
    dept = "Fraud & Disputes" if fraud else "Collections/Hardship" if hard else {"Mortgage":"Home Loans","Debt collection":"Collections/Hardship"}.get(prod["label"], "Customer Support")
    ss = key_sentences(text)
    return dict(masked_text=text, pii=pii, headline=(ss[0] if ss else text)[:90], summary=" ".join(ss), product=prod,
        sentiment=comp, emotions=emotions(text), fraud_evidence=fraud, hardship_evidence=hard, urgency_evidence=urg,
        priority=pr, priority_reasons=why or ["No escalation signals; default P3"], department=dept)
