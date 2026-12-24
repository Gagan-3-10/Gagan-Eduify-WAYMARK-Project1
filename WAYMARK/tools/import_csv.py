"""Converts data/resume_dataset_2.csv -> data/dataset_candidates.json (deduplicated by email, truncated skills repaired)."""
import json, pathlib, pandas as pd
r = pathlib.Path(__file__).parent
d = pd.read_csv(r/"../data/resume_dataset_2.csv").drop_duplicates("Email").dropna(subset=["Name", "Email"]).reset_index(drop=True)
cnt = pd.Series([s.strip() for v in d.Skills.dropna() for s in v.split(",")]).value_counts()
canon = [s for s, n in cnt.items() if n >= 5]
def fix(s):
    s = s.strip()
    if s in canon: return s
    m = [c for c in canon if c.startswith(s) and len(s) >= 3]
    return m[0] if len(m) == 1 else s
DOM = {"Software Engineer": "Software Development", "Data Scientist": "Artificial Intelligence and Data Science", "HR Executive": "Human Resources", "Marketing Manager": "Marketing", "Financial Analyst": "Finance"}
out = []
for i, x in d.iterrows():
    lines = [l.strip() for l in str(x.Resume_Text).split("\n") if l.strip()]
    skills = [fix(s) for s in str(x.Skills).split(",")] if pd.notna(x.Skills) else []
    if not skills:
        for k, l in enumerate(lines):
            if l.startswith("Skills:") and k + 1 < len(lines): skills = [fix(s) for s in lines[k+1].split(",")]; break
    skills = list(dict.fromkeys(s for s in skills if s))
    summ = ""
    for k, l in enumerate(lines):
        if l.startswith("Worked on multiple"):
            summ = next((m for m in lines[k+1:] if not m.startswith(("Name:", "Email:", "Phone:", "Education:", "Worked on"))), ""); break
    y = int(x.Years_Experience); role = x.Job_Role
    summ = summ or (f"{role} with {y} years of experience skilled in {', '.join(skills[:3])}." if y else f"Entry-level {role} skilled in {', '.join(skills[:3])}.")
    ph = str(x.Phone).replace(".0", "") if pd.notna(x.Phone) else ""
    data = {"name": x.Name, "email": x.Email, "phone": ph, "location": "", "summary": summ,
      "education": [{"degree": "Bachelor's Degree", "institution": x.University, "year": str(int(x.Graduation_Year))}], "skills": skills,
      "experience": [{"title": role, "company": "", "period": f"{y} years", "points": [f"{y} years of experience working as a {role}."]}] if y else [],
      "internships": [], "projects": [{"name": "Industry-relevant projects", "desc": f"Worked on multiple industry-relevant projects demonstrating expertise in {', '.join(skills[:3])}.", "tech": ", ".join(skills[:5])}] if skills else [],
      "certifications": [], "achievements": [], "languages": [], "linkedin": "", "github": "", "total_exp": float(y), "raw": "\n".join(lines)}
    out.append({"cid": f"WM-{101+i:03d}", "role": role, "domain": DOM[role], "exp": float(y), "source": "dataset", "data": data})
json.dump(out, open(r/"../data/dataset_candidates.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "dataset candidates")
