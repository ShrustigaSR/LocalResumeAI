# `PROJECT_CONTEXT.md`

# LocalResumeAI

## 1. Project Overview

LocalResumeAI is a privacy-first AI application that analyzes and optimizes resumes against target job descriptions.

The application is primarily designed to run locally.

The core idea is:

```text
Resume
   +
Job Description
   |
   v
Document Parsing
   |
   v
Structured Data
   |
   +----------------------+
   |                      |
   v                      v
Keyword Matching      Semantic Matching
   |                      |
   +----------+-----------+
              |
              v
         Local LLM
          Ollama
              |
              v
       Structured Analysis
              |
              v
       Grounded Optimization
              |
              v
         RenderCV
              |
              v
     Tailored Resume PDF

```

---

## 2. Primary Goals

The project should demonstrate:

### AI Engineering

* Local LLM inference
* Prompt engineering
* Structured LLM output
* Pydantic validation
* Embeddings
* Semantic matching
* Hallucination prevention
* AI evaluation
* Model comparison

### Data Engineering

* Document ingestion
* Data normalization
* Structured extraction
* Data validation
* Deterministic matching
* Data lineage/evidence tracking
* Local persistence

### Software Engineering

* Python application architecture
* Service separation
* FastAPI
* Streamlit
* Testing
* Type checking
* Linting
* Docker
* CI/CD

---

## 3. Core User Problem

A user has:

* Existing Resume

and wants to apply for:

* Target Job

The application should help answer:

* How closely does the resume match the job?
* Which skills match?
* Which skills are missing?
* Which resume sections are relevant?
* Which bullets could be improved?
* What keywords should be emphasized?
* What claims can safely be rewritten?
* What claims cannot be added?
* What would the tailored resume look like?

---

## 4. Privacy Model

The application is local-first.

Default:

```text
User Machine
│
├── Resume
├── Job Description
├── Docling
├── Ollama
├── Embeddings
├── SQLite
└── Generated Resume

```

No user data should leave the machine by default.

A future hosted demo may exist, but it must use sanitized sample data.

---

## 5. Initial Technology Stack

* **Language:** Python 3.12+
* **UI:** Streamlit
* **API:** FastAPI
* **Document processing:** Docling
* **LLM:** Ollama
* **Structured output:** Pydantic
* **Embeddings:** `sentence-transformers`
* **Similarity:** `scikit-learn`
* **Database:** SQLite
* **Resume generation:** RenderCV
* **Testing:** pytest
* **Code quality:** ruff, mypy, pre-commit
* **Containerization:** Docker
* **CI/CD:** GitHub Actions

---

## 6. Why These Technologies Exist

### Docling

Used to parse resumes and job descriptions.

Responsibilities:

* Read documents.
* Extract text.
* Preserve document structure where possible.
* Normalize content.

*Docling should not perform resume optimization.*

### Ollama

Used for local LLM inference.

Responsibilities:

* Job description interpretation.
* Resume analysis.
* Grounded recommendations.
* Resume bullet rewriting.
* Structured analysis.

*Ollama must not determine deterministic scores.*

### Pydantic

Used for structured application and LLM data.

Responsibilities:

* Validate domain models.
* Validate LLM responses.
* Enforce required fields.
* Reject malformed output.

### `sentence-transformers`

Used for semantic similarity.

Example: `"data ingestion pipeline"` and `"ETL workflow for ingesting enterprise datasets"` may be semantically related even without exact keyword overlap.

### `scikit-learn`

Used for deterministic similarity calculations and supporting matching algorithms.

### RenderCV

Used to convert structured resume data into a professional resume document/PDF.

### Streamlit

Initial UI.

Responsibilities:

* File upload
* Job description input
* Analysis controls
* Results
* Recommendations
* Resume preview/download

*Business logic must not be embedded directly into Streamlit components.*

### FastAPI

Introduced after the core application works.

Responsibilities:

* API boundary
* Request/response models
* Service access
* Future separation between UI and backend

### SQLite

Local persistence.

Potential stored information:

* resume versions
* job descriptions
* analyses
* skill matches
* generated resume metadata

*Do not store personal data permanently unless the user explicitly chooses to do so.*

---

## 7. Resume Data Model

A resume should eventually be represented approximately as:

```text
Resume
├── metadata
├── contact
├── summary
├── skills
├── experience[]
│   ├── company
│   ├── title
│   ├── dates
│   └── bullets[]
├── education[]
├── certifications[]
└── projects[]

```

The exact model should be designed incrementally.

---

## 8. Job Description Data Model

A job description should eventually contain:

```text
JobDescription
├── title
├── company
├── summary
├── required_skills[]
├── preferred_skills[]
├── responsibilities[]
├── qualifications[]
└── raw_content

```

The model should preserve source text where useful.

---

## 9. Matching Model

The application will eventually produce:

```text
Analysis
├── deterministic_score
├── semantic_score
├── final_score
├── matched_skills[]
├── missing_skills[]
├── related_skills[]
├── evidence[]
├── recommendations[]
└── rewritten_bullets[]

```

The exact scoring formula must be documented when implemented.

---

## 10. Deterministic vs AI Responsibilities

### Python / Application logic

Must handle:

* File handling
* Parsing
* Schema validation
* Skill normalization
* Exact keyword matching
* Counts
* Scores
* IDs
* Persistence
* Evidence references

### LLM

May handle:

* Interpretation
* Classification
* Rewriting
* Summarization
* Recommendations

*The LLM must not invent facts.*

---

## 11. Hallucination Prevention

Example:

* **Source resume:** Python, AWS, Snowflake, SQL, ETL
* **Target JD:** Python, AWS, Snowflake, Kafka, Spark, Databricks

The system should produce:

```text
Matched:
Python
AWS
Snowflake

Missing:
Kafka
Spark
Databricks

```

It may recommend:

> Consider highlighting existing ETL experience because it is relevant to the job's data pipeline requirements.

It must **NOT** produce:

> Built Spark pipelines using Kafka and Databricks.

---

## 12. Grounded Resume Rewriting

The optimizer should transform existing facts.

* **Example source:** Built ETL pipelines using Python and Snowflake.
* **Possible output:** Developed production-grade ETL pipelines using Python and Snowflake to support scalable analytics workflows.

*(This is acceptable if supported by the source.)*

Adding:

> Built Apache Spark streaming pipelines.

*(Is not acceptable unless supported by source evidence.)*

---

## 13. Caveman Prompting

The project uses a concise internal prompting strategy.

Example:

> Caveman mode.
> Read source facts.
> Extract technical requirements.
> No filler.
> No invented experience.
> Be concise.
> Return requested schema only.

This is intended to reduce:

* unnecessary output
* context consumption
* ambiguity
* local inference latency

*Final user-facing output must remain professional.*

---

## 14. Local Model Strategy

* Do not hardcode a specific LLM into the architecture.
* The application should support configurable Ollama models.
* The project should eventually benchmark multiple models.

Potential evaluation dimensions:

* JSON validity
* Skill extraction accuracy
* Hallucination rate
* Response latency
* Token usage
* Recommendation quality

The final model choice should be based on measured results rather than popularity alone.

---

## 15. Evaluation

The project should eventually include a small sanitized evaluation dataset.

```text
evaluation/
├── datasets/
│   ├── case_001/
│   ├── case_002/
│   └── case_003/
└── evaluate.py

```

Potential metrics:

* Skill extraction precision
* Skill extraction recall
* Matching accuracy
* Semantic matching quality
* JSON validation rate
* Hallucination rate
* Average latency

---

## 16. Versioned Resume Workflow

The application should eventually support:

```text
Base Resume
│
├── Job A
│   └── Tailored Resume
│
├── Job B
│   └── Tailored Resume
│
└── Job C
    └── Tailored Resume

```

Each generated version should retain:

* Target job
* Match analysis
* Changes
* Evidence
* Generated resume data
* Creation timestamp

---

## 17. Public GitHub Repository

The repository should be public eventually.

It must contain:

* source code
* tests
* documentation
* architecture diagram
* sanitized examples
* setup instructions
* CI configuration
* Docker configuration

It must **NOT** contain:

* real personal resume
* private job applications
* secrets
* API keys
* personal databases
* model weights
* generated private documents

---

## 18. Deployment Strategy

* **Primary product:** Local machine + Ollama + Local documents
* **Public demonstration:** GitHub $\downarrow$ Hosted Streamlit demo

The public demo should use sanitized sample data. The full local Ollama workflow remains the primary privacy-focused mode.

---

## 19. Development Philosophy

Build from simple to complex.

Order:

```text
Domain models
     ↓
Document parser
     ↓
Deterministic analysis
     ↓
Streamlit
     ↓
Ollama
     ↓
Structured LLM output
     ↓
Semantic matching
     ↓
Evidence tracking
     ↓
SQLite
     ↓
RenderCV
     ↓
FastAPI
     ↓
Docker
     ↓
CI/CD
     ↓
Deployment

```

*Do not reverse this order without a concrete reason.*

---

## 20. Definition of Successful Project

The project is successful when a user can:

* Run the application locally.
* Upload a resume.
* Provide a target job description.
* Parse both documents.
* See extracted information.
* See deterministic skill matching.
* See missing skills.
* See semantic matches.
* Receive grounded LLM recommendations.
* Receive rewritten bullets without fabricated experience.
* Inspect evidence.
* Generate a tailored resume.
* Export the resume as PDF.
* Repeat the workflow for multiple jobs.

The project should remain understandable to another engineer reading the repository.

### Type Checking

The project uses mypy with strict mode.

Run:

```powershell
uv run python -m mypy src/ tests/
