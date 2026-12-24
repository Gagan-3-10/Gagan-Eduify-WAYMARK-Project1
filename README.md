# WAYMARK – AI-Powered Resume Screening System

WAYMARK is an intelligent recruitment decision-support system designed to simplify and improve the resume screening process. It analyzes candidate resumes against job descriptions, calculates matching scores, ranks candidates, and provides detailed explanations to help recruiters make informed hiring decisions.

The system evaluates skills, education, experience, projects, and certifications using Natural Language Processing (NLP) and Machine Learning techniques.

> **Note:** WAYMARK assists recruiters in evaluating candidates. It does not automatically reject candidates or make final hiring decisions.

---

##  Project Overview

The entire application runs through a single self-contained `index.html` file. No server, database, or installation is required.

Candidate data, job descriptions, and the machine learning model run entirely within the browser.

### Problem Statement

Companies receive hundreds of resumes for every job opening. Manually reviewing and comparing resumes is time-consuming, repetitive, and inconsistent. Qualified candidates may also be overlooked during manual screening.

WAYMARK addresses these challenges by:

- Accepting one or multiple candidate resumes.
- Extracting skills, education, and experience from resumes.
- Identifying skills and requirements from job descriptions.
- Comparing candidates against job requirements using NLP and Machine Learning.
- Calculating matching scores and ranking candidates.
- Providing detailed candidate evaluation reports.
- Helping recruiters identify suitable candidates efficiently.

---

##  Key Features

| Module | Description |
|---|---|
| **Dashboard** | Displays candidate statistics, average match scores, top three candidates, charts, missing skills, and model performance information. |
| **Job Descriptions** | Includes 13 predefined job descriptions and allows recruiters to create custom job descriptions by typing, pasting, or uploading PDF, DOCX, and TXT files. |
| **Candidate Management** | Provides 575 sample candidate profiles with search, filtering, and pagination. |
| **Resume Viewer** | Displays candidate resumes in a clean A4 document format with print and PDF-saving options. |
| **Screen New Resumes** | Allows recruiters to upload multiple resumes or paste resume text and instantly view screening results. |
| **Screen Existing Candidates** | Screens the existing candidate database against predefined or newly created job descriptions. |
| **Ranking System** | Ranks candidates based on matching scores with sortable tables and filtering options. |
| **Candidate Pipeline** | Supports drag-and-drop candidate management through Pending, Shortlisted, and Rejected stages. |
| **Candidate Analysis** | Provides detailed explanations, radar charts, matched skills, missing skills, strengths, and areas requiring further evaluation. |
| **Shortlist Management** | Allows recruiters to shortlist candidates and export shortlisted candidate details as CSV files. |
| **Private Notes** | Enables recruiters to maintain individual notes for candidates. |
| **CSV Export** | Allows downloading screening results and shortlisted candidate information. |

---

##  Screenshots

Add your project screenshots inside the `docs/screenshots/` directory.

| Dashboard | Ranking Results |
|---|---|
| ![Dashboard](docs/screenshots/dashboard.png) | ![Results](docs/screenshots/results.png) |

| Resume Screening | Resume Viewer |
|---|---|
| ![Screen](docs/screenshots/screen.png) | ![Resume](docs/screenshots/resume.png) |

---

##  Technologies Used

- **HTML5** – Application structure.
- **CSS3** – Styling and user interface.
- **JavaScript** – Application functionality and interactions.
- **Natural Language Processing (NLP)** – Resume and job description analysis.
- **Machine Learning** – Candidate matching and ranking.
- **TF-IDF** – Text similarity calculation.
- **Logistic Regression** – Candidate relevance prediction.
- **Local Storage** – Browser-based data persistence.
- **PDF.js** – PDF document processing.
- **Mammoth.js** – DOCX document processing.

---

##  Getting Started

### Prerequisites

You only need:

- A modern web browser (Google Chrome, Microsoft Edge, or Firefox).
- Git (optional, for cloning the repository).

No additional installation is required.

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/waymark.git
```

Navigate to the project directory:

```bash
cd waymark
```

Alternatively, download the ZIP file from GitHub and extract it.

### 2. Run the Application

**Windows:**

```bash
start index.html
```

**macOS:**

```bash
open index.html
```

**Linux:**

```bash
xdg-open index.html
```

You can also open the project in Visual Studio Code and use the Live Server extension.

### 3. Optional: Run Using a Local Server

```bash
python -m http.server 8000
```

Open the following address in your browser:

```text
http://localhost:8000
```

> **Note:** During the first load, the machine learning model takes a few seconds to train in the browser. If the application does not display the latest updates, refresh the page using `Ctrl + F5`.

---

##  How to Use WAYMARK

1. **Dashboard:** Select a job description from the dropdown to view candidate statistics, top matches, and analysis charts.

2. **Job Descriptions:** View predefined job descriptions or create new ones using the custom job description option.

3. **Resume Screening:** Upload new resumes or screen existing candidates against selected job descriptions.

4. **Screening Results:** View candidate rankings, matching scores, eligibility information, and detailed explanations.

5. **Candidate Analysis:** Open the `Why?` section to understand matched skills, missing skills, strengths, and areas requiring further evaluation.

6. **Resume Viewer:** Open individual candidate resumes to review their complete profiles.

7. **Candidate Pipeline:** Manage candidates through Pending, Shortlisted, and Rejected stages.

8. **Shortlisted Candidates:** View shortlisted candidates across different job descriptions and export the results.

All uploaded candidates, custom job descriptions, screening results, notes, and shortlist information are stored in browser Local Storage.

Clearing browser site data will reset the application data.

---

##  How the Screening System Works

WAYMARK uses classical NLP techniques and a lightweight Machine Learning model. It does not depend on external AI services.

### 1. Skill Extraction and Normalization

The system uses a predefined vocabulary of approximately 100 skills with aliases.

For example:

- Amazon Web Services → AWS
- JS → JavaScript

It identifies relevant skills from resumes and job descriptions.

Requirements such as "AWS or Microsoft Azure" are treated as either-or requirements.

### 2. Context-Aware Skill Evaluation

The system evaluates how skills are presented in candidate resumes.

- **100% credit:** When a required skill appears in both the skills section and practical experience, projects, or certifications.
- **70% credit:** When a required skill appears in only one relevant section.

Repeated keywords do not increase the score, and longer resumes do not receive additional advantages.

### 3. Candidate Evaluation Parameters

WAYMARK evaluates candidates using six major features.

| Parameter | Description |
|---|---|
| Required Skills | Measures the percentage of required skills covered by the candidate. |
| Preferred Skills | Evaluates the candidate's coverage of preferred skills. |
| TF-IDF Similarity | Calculates text similarity between the job description and resume using unigrams and bigrams. |
| Experience Fit | Evaluates years of experience and required skills used in work history. |
| Education Match | Evaluates qualification, related IT fields, and degree requirements. |
| Projects & Certifications | Measures the relevance of projects and certifications to the job requirements. |

### 4. Machine Learning Model

WAYMARK uses Logistic Regression with:

- Standardized features.
- Gradient descent.
- L2 regularization.

The model is trained in the browser whenever the application loads.

It learns from approximately 7,500 labelled candidate-job pairs and is evaluated using a held-out split based on candidates.

The reported held-out accuracy is approximately 94% in testing.

### 5. Final Matching Score

The final score combines model relevance probability and a weighted composite score.

**Formula:**

```text
Final Score = 60 × Model Relevance Probability + 0.4 × Weighted Composite
```

**Weighted Composite:**

```text
Weighted Composite =
40 × Skills
+ 25 × Similarity
+ 15 × Experience
+ 10 × Education
+ 10 × Projects
```

This approach helps maintain score transparency and provides feature-wise explanations for candidate rankings.

### 6. Fairness and Evaluation

The following information is never used for candidate scoring:

- Name
- Gender
- Age
- Location
- Photographs

> **Important:** The training labels are based on the assigned roles of sample candidate profiles. Therefore, the reported accuracy demonstrates the working of the screening pipeline and should not be interpreted as real-world hiring accuracy. Before using WAYMARK with actual applicants, the model should be retrained using recruiter-labelled outcomes and evaluated for potential bias.

---

##  Sample Dataset

The repository contains sample candidate data for testing and demonstration purposes.

| File | Description |
|---|---|
| `candidates.json` | 100 synthetic IT candidate profiles. |
| `dataset_candidates.json` | 475 imported candidate profiles. |
| `job_descriptions.json` | 13 predefined job descriptions. |
| `resume_dataset_2.csv` | Source dataset used for importing candidate profiles. |

### Predefined Job Descriptions

WAYMARK includes the following 13 job descriptions:

1. Python Developer
2. Full Stack Developer
3. Cloud Engineer
4. Data Scientist
5. Cybersecurity Analyst
6. Java Developer
7. DevOps Engineer
8. Data Analyst
9. Software Tester
10. Software Engineer
11. Financial Analyst
12. HR Executive
13. Marketing Manager

> **Data Privacy:** All candidate information included in this repository is sample data. Do not upload real candidate resumes or personal information to a public GitHub repository.

---

##  Project Structure

```text
WAYMARK/
│
├── index.html
├── README.md
├── LICENSE
│
├── data/
│   ├── candidates.json
│   ├── dataset_candidates.json
│   ├── job_descriptions.json
│   └── resume_dataset_2.csv
│
├── tools/
│   ├── template.html
│   ├── vocab.json
│   ├── import_csv.py
│   └── build.py
│
└── docs/
    └── screenshots/
        ├── dashboard.png
        ├── results.png
        ├── screen.png
        └── resume.png
```

### Directory Description

- **index.html:** Complete application containing the user interface, data, and machine learning functionality.
- **data/:** Contains candidate datasets, job descriptions, and source CSV files.
- **tools/:** Contains application templates, skill vocabulary, and Python scripts.
- **docs/screenshots/:** Stores application screenshots for project documentation.

---

##  Rebuilding from Source

The `index.html` file is generated using the source template and data files.

If you modify the application or dataset, follow these steps.

### 1. Install Dependencies

```bash
pip install pandas
```

### 2. Import Candidate Dataset

Run this command only when the source CSV file has been modified.

```bash
python tools/import_csv.py
```

### 3. Rebuild the Application

```bash
python tools/build.py
```

This regenerates the `index.html` file.

To add new skills, update `tools/vocab.json` with the required skills and aliases, then rebuild the application.

---

##  GitHub Deployment

### Upload the Project to GitHub

Initialize Git inside the project folder:

```bash
git init
```

Add all project files:

```bash
git add .
```

Commit the changes:

```bash
git commit -m "Initial release of WAYMARK"
```

Set the main branch:

```bash
git branch -M main
```

Connect your GitHub repository:

```bash
git remote add origin https://github.com/<your-username>/waymark.git
```

Push the project:

```bash
git push -u origin main
```

### Deploy Using GitHub Pages

WAYMARK can be hosted for free using GitHub Pages.

1. Open your GitHub repository.
2. Navigate to **Settings**.
3. Select **Pages**.
4. Under Build and Deployment, choose **Deploy from a branch**.
5. Select the `main` branch.
6. Select the `/ (root)` folder.
7. Click **Save**.

Your application will be accessible at:

```text
https://<your-username>.github.io/waymark/
```

---

##  Limitations

- Resume parsing is rule-based and works best with standard resume sections such as Education, Experience, Projects, and Skills.
- Scanned image-based PDF resumes are not supported.
- PDF and DOCX processing requires PDF.js and Mammoth.js libraries from a CDN, requiring an internet connection for initial loading.
- TXT files and pasted resume text can be processed offline.
- Candidate information is stored in browser Local Storage, with approximately 5 MB of available storage.
- Data is specific to the browser and device. Multi-user functionality is not available.
- Skill detection is limited to a predefined vocabulary of approximately 100 skills.
- The system currently supports English-language resumes.
- Matching scores are intended to support recruiter evaluation, not replace human decision-making.

---

##  Future Enhancements

- Integration of sentence embeddings for deeper semantic resume matching.
- Machine learning model improvement using recruiter feedback.
- Backend integration with Supabase or PostgreSQL.
- Secure user authentication and role-based access.
- Shared candidate shortlists across recruiters.
- Side-by-side comparison of multiple candidates.
- OCR support for scanned resumes.
- Multilingual resume processing.
- Bias and fairness audit reports.
- Interview scheduling and recruitment workflow integration.
