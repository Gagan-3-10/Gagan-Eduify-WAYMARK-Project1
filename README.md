WAYMARK
WAYMARK is a recruitment decision-support tool. A recruiter picks a job description, WAYMARK reads every candidate's resume, calculates a match score from 0 to 100, ranks the candidates, and explains each score with matched skills, missing skills, strengths and areas that need a closer look.
The whole application is one self-contained index.html file. There is no server, no database and no installation. Candidate data, job descriptions and the machine learning model run entirely in the browser.
Problem statement
Companies receive hundreds of resumes for every opening. Reading and comparing them by hand is slow, repetitive and inconsistent, and qualified people can be missed. WAYMARK reduces that effort by:
accepting a job description and one or many resumes,
extracting skills, education and experience from each resume,
identifying the skills and requirements in the job description,
comparing each candidate with the job using NLP and machine learning,
calculating a matching score and ranking candidates by relevance,
helping the recruiter quickly find the best people to evaluate further.
The ranking is advice for the recruiter. It never rejects anyone automatically and does not make hiring decisions.
Key features
Area
What you get
Dashboard
Totals, average match score, top three matches for the selected job, a chart of candidates per match level, candidates by field, the most common missing skills, and a panel explaining the model.
Job descriptions
13 ready-made jobs (IT and non-IT). Create your own by typing, pasting or uploading a PDF, DOCX or TXT file, and WAYMARK extracts the skills for you to edit before saving. A new job is screened as soon as it is saved.
Candidates
575 sample profiles with search by name or skill, filters for field, education and experience, and pagination.
Resume viewer
Every candidate opens as a clean white A4 resume that can be printed or saved as PDF.
Screen a new resume
Pick a job, upload PDF/DOCX/TXT files or paste resume text, and instantly see the score, rank, matched and missing skills, a radar chart, strengths and concerns.
Screen existing candidates
Rank the whole pool (or one field) against any job, including jobs you created.
Ranking results
Sortable table and a drag-and-drop pipeline (Pending, Shortlisted, Rejected), filters for score, status, skill and field, private notes, and CSV export.
Explanations
A "Why?" panel for every candidate with a radar chart, per-factor contribution and plain-language strengths and gaps.
Shortlist
Star any candidate from anywhere. A dedicated page lists everyone shortlisted, with the jobs they matched best, and exports to CSV.

Quick start
No installation is required. You only need a modern browser (Chrome, Edge or Firefox).
1. Get the project
git clone https://github.com/<your-username>/waymark.git
cd waymark
Or download the ZIP from GitHub and extract it.
2. Open the app
System
Command (run inside the project folder)
Windows (PowerShell or VS Code terminal)
start index.html
macOS
open index.html
Linux
xdg-open index.html

You can also double-click index.html, or in VS Code install the Live Server extension, right-click index.html and choose Open with Live Server.
3. Optional: run on a local web server
python -m http.server 8000
Then open http://localhost:8000.
The first load takes a few seconds while the model trains in your browser. If you ever see an old version after updating the files, press Ctrl + F5.
How to use WAYMARK
Dashboard – choose a job in the dropdown to see its best matches and charts.
Job descriptions – open View job description to read a job, or Screen candidates to rank everyone against it. Use + New job description to add your own.
Screen – use Screen a new resume to upload or paste a resume and see how that person fits a job, or Screen existing candidates to rank the pool against any job.
Results – filter the ranking, open Why? for the explanation, open Resume for the full resume, add notes, and use ☆ to shortlist. Switch to Pipeline view to drag candidates between stages.
Shortlisted – review everyone you picked across all jobs and export the list.
Your uploaded candidates, custom jobs, results and shortlist are stored in your browser's local storage. Clearing the site data resets the app.
How the screening works
WAYMARK uses classical NLP and a small machine learning model. It does not call any external AI service.
1. Skill extraction and normalisation A vocabulary of about 100 skills with aliases (for example Amazon Web Services and AWS, or JS and JavaScript) is matched against resumes and job descriptions. Requirements such as "AWS or Microsoft Azure" are treated as one either-or requirement.
2. Context-aware skill credit A required skill earns full credit when it is both listed in the skills section and used in experience, projects or certifications. It earns 70% credit when it appears in only one place. Repeated keywords are not rewarded, and resume length does not increase the score.
3. Six features for every candidate and job pair
Feature
What it measures
Required skills
Share of required skills covered
Preferred skills
Share of preferred skills covered
TF-IDF similarity
Cosine similarity between the job text and the resume (unigrams and bigrams, sublinear term frequency)
Experience fit
Years against the requested range, plus required skills used in work history
Education match
Matches the listed qualification, a related IT field, or a stated degree level
Projects and certifications
Relevance of projects and certifications to the job's skills

4. Trained model A logistic regression (standardised features, gradient descent, L2 regularisation) is trained in the browser each time the page loads. It learns from about 7,500 labelled candidate and job pairs and is evaluated on pairs it never saw during training (a held-out split by candidate). The dashboard reports the held-out accuracy, which is around 94% in testing.
5. Final score
score = 60 × model relevance probability  +  0.4 × weighted composite
weighted composite = 40 × skills + 25 × similarity + 15 × experience + 10 × education + 10 × projects
The weighted composite keeps the score transparent and stops it from saturating, and every ranking can be explained feature by feature.
6. What is not used Name, gender, age, location and photos are never used in scoring.
Honest note on the model. Training labels come from the role of each sample profile (for example, a Cloud Engineer profile counts as relevant to the Cloud Engineer job). That shows the pipeline works end to end, but the accuracy figure is not a measure of real-world hiring accuracy. Before using WAYMARK on real applicants, retrain it on your own recruiter-labelled outcomes and review it for bias.
Sample data
All candidate data in this repository is sample data for testing. Do not commit real candidate information to a public repository.
data/candidates.json – 100 synthetic IT profiles generated for testing.
data/dataset_candidates.json – 475 profiles imported from data/resume_dataset_2.csv (one record per unique email, with truncated skill names repaired).
data/job_descriptions.json – 13 job descriptions: Python Developer, Full Stack Developer, Cloud Engineer, Data Scientist, Cybersecurity Analyst, Java Developer, DevOps Engineer, Data Analyst, Software Tester, Software Engineer, Financial Analyst, HR Executive and Marketing Manager.
Project structure
waymark/
├── index.html                  # The complete app (data, model and UI in one file)
├── README.md
├── LICENSE
├── data/
│   ├── candidates.json         # 100 synthetic IT profiles
│   ├── dataset_candidates.json # 475 imported profiles
│   ├── job_descriptions.json   # 13 job descriptions
│   └── resume_dataset_2.csv    # Source file for the imported profiles
├── tools/
│   ├── template.html           # App source (HTML, CSS, JavaScript)
│   ├── vocab.json              # Skill vocabulary and aliases
│   ├── import_csv.py           # Converts the CSV into dataset_candidates.json
│   └── build.py                # Embeds the data into template.html -> index.html
└── docs/
    └── screenshots/            # Add your screenshots here
Rebuilding from source
index.html is generated. Edit tools/template.html or the files in data/, then rebuild:
pip install pandas
python tools/import_csv.py   # only needed if you change the CSV
python tools/build.py        # regenerates index.html
To add a skill, add it with its aliases to tools/vocab.json and rebuild.
Publishing on GitHub
git init
git add .
git commit -m "Initial release of WAYMARK"
git branch -M main
git remote add origin https://github.com/<your-username>/waymark.git
git push -u origin main
To host it for free, open the repository on GitHub, go to Settings → Pages, choose Deploy from a branch, select main and the / (root) folder, and save. WAYMARK will be live at https://<your-username>.github.io/waymark/.
Limitations
Resume parsing is rule-based. It works best when resumes use common section headings such as Education, Experience, Projects and Skills. Scanned image PDFs are not supported.
Reading PDF and DOCX files loads two small libraries (pdf.js and mammoth) from a CDN the first time, so it needs an internet connection once. TXT files and pasted text work offline.
Data lives in your browser's local storage (about 5 MB), so it is per browser and per device. There is no multi-user support.
Skill detection covers a fixed vocabulary of about 100 skills and English-language resumes.
Scores are a decision aid. A recruiter should always review the resume and explanation before acting.
Future enhancements
Sentence-embedding similarity for deeper semantic matching.
Training on recruiter feedback (shortlist and reject decisions) to improve the model over time.
A backend with a database (for example Supabase or PostgreSQL), user accounts and shared shortlists.
Side-by-side comparison of two to four candidates.
OCR for scanned resumes and support for more languages.
Bias and fairness audit reports, and interview scheduling.
