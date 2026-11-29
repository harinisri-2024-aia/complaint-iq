"""python train.py ../data/complaints.csv  (CFPB columns: 'Consumer complaint narrative','Product')"""
import sys, pandas as pd, joblib
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, f1_score, confusion_matrix
import json
df = pd.read_csv(sys.argv[1]).dropna(subset=["Consumer complaint narrative","Product"])
df = df.groupby("Product").filter(lambda g: len(g) >= 20)
if len(df) < 100: sys.exit(f"Only {len(df)} usable rows; need >=100. Model NOT trained.")
Xtr, Xte, ytr, yte = train_test_split(df["Consumer complaint narrative"], df["Product"], test_size=.2, stratify=df["Product"], random_state=42)
pipe = Pipeline([("cv", CountVectorizer(stop_words="english", min_df=2)), ("nb", MultinomialNB())]).fit(Xtr, ytr)
pr = pipe.predict(Xte); labels = list(pipe.classes_)
m = {"macro_f1": f1_score(yte, pr, average="macro"), "report": classification_report(yte, pr, output_dict=True),
     "labels": labels, "confusion": confusion_matrix(yte, pr, labels=labels).tolist(), "n_train": len(Xtr), "n_test": len(Xte)}
joblib.dump({"pipe": pipe}, "model_nb.joblib"); json.dump(m, open("metrics_nb.json","w"))
print("Macro-F1:", round(m["macro_f1"],3))
