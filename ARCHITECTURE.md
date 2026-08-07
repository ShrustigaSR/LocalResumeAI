# `ARCHITECTURE.md`

# LocalResumeAI Architecture

## 1. Architectural Goal

Build a modular, local-first resume optimization system where:

* Document processing is deterministic.
* Matching is explainable.
* LLM usage is isolated.
* LLM output is structured and validated.
* Resume rewriting is grounded in source evidence.
* Personal data remains local by default.
* Each component can be tested independently.

---

## 2. High-Level Architecture

```text
                         USER
                          |
                          v
                  +---------------+
                  |   Streamlit   |
                  |      UI       |
                  +-------+-------+
                          |
                          v
                  +---------------+
                  | Application   |
                  |   Services    |
                  +-------+-------+
                          |
          +---------------+---------------+
          |               |               |
          v               v               v
   +-------------+ +-------------+ +-------------+
   |  Document   | |  Matching   | |    LLM      |
   |  Processing | |   Engine    | |   Service   |
   +------+------+ +------+------+ +------+------+
          |               |               |
          v               |               v
      Docling             |            Ollama
                          |
              +-----------+-----------+
              |                       |
              v                       v
       Deterministic             Semantic
         Matching                Matching
              |                       |
              +-----------+-----------+
                          |
                          v
                   +-------------+
                   |  Pydantic   |
                   | Validation  |
                   +------+------+
                          |
             +------------+------------+
             |                         |
             v                         v
        +----------+             +-----------+
        |  SQLite  |             | RenderCV  |
        +----------+             +-----+-----+
                                      |
                                      v
                                  PDF Resume

```

---

## 3. Architectural Layers

### Layer 1 — Presentation

Initial implementation: **Streamlit**

Responsibilities:

* File upload
* User input
* Display analysis
* Display scores
* Display recommendations
* Trigger workflows
* Display errors
* Download generated output

*The UI must not contain business logic.*

---

## 4. Application Layer

The application layer coordinates workflows.

Potential services:

```text
app/services/
├── document_service.py
├── resume_service.py
├── job_service.py
├── matching_service.py
├── analysis_service.py
├── optimization_service.py
└── generation_service.py

```

Services coordinate lower-level components and must not contain UI code.

---

## 5. Domain Layer

The domain layer contains models and business concepts.

Potential structure:

```text
app/domain/
├── resume.py
├── job.py
├── document.py
├── skill.py
├── analysis.py
├── evidence.py
└── errors.py

```

*Domain models should not depend on Streamlit or FastAPI.*

---

## 6. Document Processing

```text
Input file
    |
    v
Document Parser
    |
    v
Docling
    |
    v
Normalized Document
    |
    v
Domain Model

```

The parser should hide Docling-specific implementation details from the rest of the application.

For example, `DoclingDocument` should not become the application's primary domain model. Instead:

```text
Docling
   ↓
Parser adapter
   ↓
Application Document model

```

---

## 7. Resume Processing

```text
Resume PDF
    |
    v
Docling
    |
    v
Normalized document
    |
    v
Resume extractor
    |
    v
Resume model

```

Resume model structure:

```text
Resume
├── metadata
├── summary
├── skills
├── experience[]
├── education[]
├── certifications[]
└── projects[]

```

---

## 8. Job Description Processing

```text
Job Description
       |
       v
Docling / text parser
       |
       v
Normalized document
       |
       v
Job extractor
       |
       v
JobDescription

```

Potential model:

```text
JobDescription
├── title
├── company
├── summary
├── required_skills[]
├── preferred_skills[]
├── responsibilities[]
└── qualifications[]

```

---

## 9. Skill Normalization

Different terms may refer to the same technology.

Examples:

* `PostgreSQL`, `postgres`, `Postgres` $\rightarrow$ normalize to `postgresql`
* `AWS Lambda`, `lambda`, `Amazon Lambda` $\rightarrow$ normalize to `aws lambda`

Skill normalization must be deterministic where possible. Maintain an explicit normalization layer and do not rely entirely on the LLM.

---

## 10. Deterministic Matching

First matching layer:

```text
Resume skills
      +
Job requirements
      |
      v
Normalization
      |
      v
Exact/keyword matching
      |
      v
Matched / Missing

```

Example:

* **Required:** Python, AWS, Snowflake, Kafka
* **Resume:** Python, AWS, Snowflake, SQL

Result:

```text
Matched:
Python
AWS
Snowflake

Missing:
Kafka

```

---

## 11. ATS-Style Score

The initial deterministic score may use:

$$\frac{\text{matched\_required\_skills}}{\text{total\_required\_skills}} \times 100$$

Example:

* 8 matched
* 10 required
* $\text{Score} = 80\%$

The actual implementation must document the formula. Future scoring can combine keyword score, semantic score, and experience relevance, but the formula must remain deterministic and explainable.

---

## 12. Semantic Matching

Semantic matching is a separate layer.

```text
Job requirement
      |
      v
Embedding
      |
      v
Similarity search
      |
      v
Resume evidence

```

Example:

* **Job:** *"Build scalable data ingestion pipelines."*
* **Resume:** *"Developed automated ETL workflows for ingesting enterprise datasets."*

These may have high semantic similarity. Semantic matching should provide:

* `requirement`
* `evidence`
* `similarity_score`

*Do not use semantic similarity alone to claim that a candidate has a skill.* Semantic similarity identifies potentially relevant evidence.

---

## 13. Combined Matching

Eventually:

```text
                 Job Requirement
                       |
             +---------+---------+
             |                   |
             v                   v
       Keyword Match       Semantic Match
             |                   |
             +---------+---------+
                       |
                       v
                Matching Result

```

A matching result should remain explainable.

Example:

* **Skill:** Data Engineering
* **Keyword:** No exact match
* **Semantic evidence:** High similarity
* **Evidence:** *"Developed automated ETL pipelines..."*

---

## 14. Ollama Architecture

Ollama must be isolated behind an application interface.

```text
Application
    |
    v
LLMService
    |
    v
OllamaClient
    |
    v
Ollama
    |
    v
Local Model

```

The rest of the application should not depend directly on the Ollama SDK.

---

## 15. LLM Responsibilities

The LLM can perform:

* Job description interpretation
* Resume interpretation
* Requirement categorization
* Recommendation generation
* Bullet rewriting
* Summary generation

The LLM must **not** perform:

* Final score calculation
* Fact verification
* Evidence existence
* Database IDs
* File handling
* Security decisions

---

## 16. Structured LLM Output

LLM output should follow:

```text
Prompt
   |
   v
Ollama
   |
   v
JSON
   |
   v
Pydantic
   |
   +---- valid ----> Application
   |
   +---- invalid --> Error / retry

```

Potential model:

```text
ResumeAnalysis
├── matched_skills[]
├── missing_skills[]
├── recommendations[]
├── rewritten_bullets[]
└── evidence[]

```

---

## 17. Prompt Architecture

Prompts should live outside business logic.

Potential structure:

```text
prompts/
├── system.txt
├── extract_job_requirements.txt
├── analyze_resume.txt
├── match_evidence.txt
└── rewrite_bullets.txt

```

Prompts should be version-controlled and reviewable like code.

---

## 18. Grounded Rewriting

The rewriting workflow:

```text
Original resume bullet
        |
        v
Relevant JD requirements
        |
        v
Grounded prompt
        |
        v
Ollama
        |
        v
Structured rewritten bullet
        |
        v
Evidence validation

```

The rewritten bullet must be traceable to source information.

---

## 19. Evidence Model

Potential model:

```text
Evidence
├── source_type
├── source_id
├── source_text
├── generated_text
├── supporting_requirements[]
└── confidence

```

Example:

* **Source:** Experience bullet #4
* **Source text:** *"Built ETL pipelines using Python and Snowflake."*
* **Generated:** *"Developed production-grade ETL pipelines using Python and Snowflake for scalable analytics workflows."*
* **Supported:** Python, Snowflake, ETL

---

## 20. Hallucination Guard

The system should have multiple safeguards:

* **Before LLM:** Provide source facts explicitly.
* **During LLM:** Tell the model to use only supplied facts, and not to invent technologies, metrics, or experience.
* **After LLM:** Validate output schema, referenced skills, evidence, and unsupported claims.

---

## 21. Persistence Architecture

SQLite is introduced after the core workflow works.

Potential structure:

```text
SQLite
├── resumes
├── job_descriptions
├── analyses
├── skill_matches
├── evidence
└── resume_versions

```

The database should remain local by default.

---

## 22. Resume Generation

```text
Resume model
     |
     v
Optimization result
     |
     v
Resume YAML
     |
     v
RenderCV
     |
     v
PDF

```

The generated resume should be derived from structured data. *Do not ask the LLM to generate arbitrary PDF/HTML markup.*

---

## 23. FastAPI Architecture

FastAPI is introduced later.

Target architecture:

```text
Streamlit
    |
    | HTTP
    v
FastAPI
    |
    v
Application Services
    |
    +-------------------+
    |                   |
    v                   v
Domain              Infrastructure
                     |
              +------+------+
              |      |     |
           Docling Ollama SQLite

```

FastAPI should expose typed request/response models.

---

## 24. Docker Architecture

Later: **Docker Compose**

```text
+----------------------+
| Application          |
|                      |
| Streamlit            |
| FastAPI              |
+----------+-----------+
           |
           v
+----------------------+
| Ollama               |
|                      |
| Local LLM            |
+----------------------+

```

The exact container arrangement should be determined when Docker work begins. Do not prematurely optimize deployment.

---

## 25. Testing Architecture

```text
tests/
├── unit/
│   ├── test_models.py
│   ├── test_matching.py
│   ├── test_scoring.py
│   └── test_normalization.py
│
├── integration/
│   ├── test_docling.py
│   └── test_ollama.py
│
└── fixtures/
    ├── sample_resume.pdf
    └── sample_job_description.pdf

```

Unit tests should be independent of external services. Integration tests may use real dependencies.

---

## 26. Evaluation Architecture

Separate application tests from AI evaluation.

```text
evaluation/
├── datasets/
├── metrics/
├── evaluate.py
└── reports/

```

Evaluation should answer *"Does the system work?"* rather than merely *"Does the code execute?"*

---

## 27. Deployment Architecture

### Local

```text
Browser
   |
   v
Streamlit
   |
   v
Local services
   |
   +--> Docling
   +--> Ollama
   +--> Embeddings
   +--> SQLite
   +--> RenderCV

```

### Public demo

```text
Browser
   |
   v
Hosted Streamlit
   |
   v
Sanitized sample workflow

```

The public demo must not depend on the user's private local resume.

---

## 28. Architectural Constraints

Do not add:

* Redis
* Kafka
* Celery
* Kubernetes
* AWS infrastructure
* Snowflake
* External LLM APIs

unless a later requirement explicitly justifies them. The project is primarily a local AI application, and complexity should be earned by requirements.

---

## 29. Target Repository Structure

Initial target:

```text
local-resume-ai/
│
├── app/
│   ├── domain/
│   ├── services/
│   ├── infrastructure/
│   └── ui/
│
├── prompts/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
│
├── evaluation/
│
├── templates/
│
├── docs/
│
├── .github/
│   └── workflows/
│
├── AGENTS.md
├── PROJECT_CONTEXT.md
├── ARCHITECTURE.md
├── TASKS.md
├── README.md
├── CHANGELOG.md
├── pyproject.toml
├── Dockerfile
├── docker-compose.yml
└── .env.example

```

This structure may evolve, but any significant structural change must be justified.
