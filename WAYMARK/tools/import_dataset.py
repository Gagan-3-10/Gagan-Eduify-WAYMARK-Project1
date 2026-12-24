"""Converts data/resume_dataset_2.csv -> data/dataset_candidates.json (WAYMARK candidate format).
Cleaning: rows without skills/email dropped, duplicate emails dropped. Original values are never altered."""
import csv, json, re, pathlib
r = pathlib.Path(__file__).parent.parent / "data"
DOM = {"Data Scientist": "Artificial Intelligence and Data Science", "Software Engineer": "Software Development",
       "HR Executive": "Human Resources", "Marketing Manager": "Marketing", "Financial Analyst": "Finance"}
out, seen, skipped = [], set(), 0
for row in csv.DictReader(open(r / "resume_dataset_2.csv", encoding="utf8")):
    email, skills = row["Email"].strip(), [s.strip() for s in row["Skills"].split(",") if s.strip()]
    if not email or not skills or email in seen: skipped += 1; continue
    seen.add(email); t = row["Resume_Text"]; y = int(row["Years_Experience"]); role = row["Job_Role"].strip()
    deg = re.search(r"Education:\s*\n\s*(.+?) from", t, re.I); pj = re.search(r"Projects:\s*\n\s*(.+)\n\s*(.+)", t, re.I)
    summ = pj.group(2).strip() if pj and not pj.group(2).strip().lower().startswith("name:") else ""
    phone = row["Phone"].split(".")[0].strip()
    out.append({"cid": f"WM-D{len(out)+1:03d}", "role": role, "domain": DOM.get(role, "Other"), "exp": float(y), "source": "dataset", "data": {
        "name": row["Name"].strip(), "email": email, "phone": phone, "location": "",
        "summary": f"{role} with {y} year{'s' if y != 1 else ''} of experience. {summ}".strip() if y else f"Fresher targeting {role} roles. {summ}".strip(),
        "education": [{"degree": deg.group(1).strip() if deg else "Bachelor's Degree", "institution": row["University"].strip(), "year": row["Graduation_Year"]}],
        "skills": skills, "experience": [{"title": role, "company": "", "period": f"{y} years", "points": [f"{y} years of experience working as a {role}"]}] if y else [],
        "internships": [], "projects": [{"name": "Industry projects", "desc": pj.group(1).strip(), "tech": ", ".join(skills[:3])}] if pj else [],
        "certifications": [], "achievements": [], "languages": [], "linkedin": "", "github": "", "total_exp": float(y)}})
json.dump(out, open(r / "dataset_candidates.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(f"imported {len(out)} candidates, skipped {skipped}")
