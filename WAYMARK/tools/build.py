"""Embeds data/*.json + vocab into template.html -> ../index.html (single self-contained file)."""
import json, pathlib
r = pathlib.Path(__file__).parent
d = lambda p: json.dumps(json.load(open(p, encoding="utf8")), ensure_ascii=False, separators=(",", ":"))
data = f"const CANDS={d(r/'../data/candidates.json')};const EXTRA={d(r/'../data/dataset_candidates.json')};const JDS={d(r/'../data/job_descriptions.json')};const VOCAB={d(r/'vocab.json')};"
(r/"../index.html").write_text((r/"template.html").read_text(encoding="utf8").replace("/*DATA*/", data), encoding="utf8")
print("built index.html")
