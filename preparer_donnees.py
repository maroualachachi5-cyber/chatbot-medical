"""Prépare train/val/test (format chat) à partir des fichiers nettoyés.
Usage : python preparer_donnees.py DOSSIER_ENTREE DOSSIER_SORTIE
"""
import json, random, re, sys
from pathlib import Path

SYSTEM = ("You are a careful medical assistant for educational purposes. "
          "You do not replace a doctor. Say when you are unsure, and advise "
          "urgent care for warning signs.")
# Lignes écartées : noms de sites, texte corrompu, phrases d'IA
BAD = re.compile(r"chat\s*doctor|healthcare\s*magic|icliniq|Â|â€|\ufffd|"
                 r"language model|as an ai|chatgpt|openai|https?://|www\.", re.I)
# fichier : (colonne question, colonne réponse)
SOURCES = {
    "GenMedGPT-5k.jsonl": ("input", "output"),
    "HealthCareMagic-100k.jsonl": ("input", "output"),
    "iCliniq.jsonl": ("input", "answer_icliniq"),
}

def main(src, dst):
    seen, rows = set(), []
    for name, (qk, ak) in SOURCES.items():
        path = Path(src) / name
        if not path.exists():
            print(f"{name} : absent, ignoré")
            continue
        kept = total = 0
        with path.open(encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                total += 1
                r = json.loads(line)
                q, a = (r.get(qk) or "").strip(), (r.get(ak) or "").strip()
                key = " ".join(q.lower().split())
                if len(q) < 15 or len(a) < 30 or key in seen:
                    continue
                if BAD.search(q) or BAD.search(a):
                    continue
                seen.add(key)
                kept += 1
                rows.append({"messages": [
                    {"role": "system", "content": SYSTEM},
                    {"role": "user", "content": q},
                    {"role": "assistant", "content": a}]})
        print(f"{name} : {kept} gardés sur {total}")

    random.Random(42).shuffle(rows)
    n = len(rows)
    a, b = int(n * 0.9), int(n * 0.95)
    out = Path(dst)
    out.mkdir(parents=True, exist_ok=True)
    for split, part in (("train", rows[:a]), ("val", rows[a:b]), ("test", rows[b:])):
        with (out / f"{split}.jsonl").open("w", encoding="utf-8") as f:
            f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in part)
        print(f"{split} : {len(part)}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
