# AGENTS.md

## 1. Project Identity

Project name: LocalResumeAI

LocalResumeAI is a privacy-first, local AI application for analyzing and optimizing resumes against target job descriptions.

The application uses local document processing and local LLM inference wherever possible.

Primary goals:

* Parse resumes and job descriptions.
* Convert unstructured documents into normalized structured data.
* Extract skills and job requirements.
* Calculate deterministic resume/job matching scores.
* Perform semantic matching.
* Use a local LLM for grounded analysis and rewriting.
* Prevent hallucinated resume experience.
* Track evidence behind generated recommendations.
* Generate tailored resumes.
* Provide a simple local web interface.
* Maintain production-quality engineering practices.

---

## 2. Non-Negotiable Principles

### Privacy First

User resumes and job descriptions are private data.

Do not send user documents to external APIs unless explicitly requested and documented.

The default application workflow must work locally.

Do not introduce telemetry, analytics, tracking, or external data collection.

Never commit:

* Personal resumes
* Personal job descriptions
* Personal contact information
* API keys
* Passwords
* Tokens
* `.env` files
* Databases containing personal data
* Generated personal resumes

Use sanitized fixtures for tests and demos.

---

### No Resume Fabrication

The system must NEVER invent:

* Technologies
* Skills
* Employers
* Job titles
* Education
* Certifications
* Metrics
* Achievements
* Responsibilities
* Projects
* Years of experience

If a job description requires a skill that does not appear in the source resume, the system must identify it as missing.

Example:

Job description:

* Kafka
* Spark
* Databricks

Source resume:

* Python
* SQL
* AWS
* Snowflake

Correct:

```text
Matched:
Python
SQL
AWS
Snowflake

Missing:
Kafka
Spark
Databricks

```

Incorrect:

```text
Developed Spark and Kafka pipelines using Databricks.

```

unless that experience is explicitly present in the source resume.

---

## 3. Source-of-Truth Rules

The source resume is authoritative for the candidate's experience.

The job description is authoritative for job requirements.

The LLM is NOT authoritative for either.

The LLM may:

* Interpret
* Summarize
* Rewrite
* Classify
* Recommend

The LLM must not create facts.

Deterministic application logic must handle:

* Counts
* Scores
* Presence/absence checks
* IDs
* References
* Validation
* File handling
* Persistence

Do not delegate deterministic calculations to the LLM.

---

## 4. Architecture Rules

The intended high-level architecture is:

```text
Streamlit UI
     |
     v
Application Services
     |
     +------------------+
     |                  |
     v                  v
Document Processing   Analysis
     |                  |
     v                  +------------+
Docling                              |
                                     v
                               Matching Engine
                                     |
                    +--------------+--------------+
                    |                             |
                    v                             v
             Deterministic                  Semantic
               Matching                     Matching
                    |                             |
                    +--------------+--------------+
                                   |
                                   v
                              Ollama LLM
                                   |
                                   v
                              Pydantic
                             Validation
                                   |
                                   v
                             Resume Output
                                   |
                                   v
                               RenderCV

```

FastAPI, SQLite, Docker, CI/CD, and deployment are introduced incrementally.

Do not implement all infrastructure at the beginning.

---

## 5. Technology Decisions

Primary stack:

* Python 3.12+
* Docling
* Ollama
* Pydantic
* Streamlit
* FastAPI
* SQLite
* sentence-transformers
* scikit-learn
* RenderCV
* pytest
* ruff
* mypy
* pre-commit
* Docker
* GitHub Actions

Potential future technologies:

* ChromaDB
* Additional embedding models
* Additional local LLMs

Do not add a technology simply because it is popular.

Every dependency must have a concrete project requirement.

---

## 6. AI Framework Policy

Do NOT introduce LangChain, LangGraph, LlamaIndex, CrewAI, AutoGen, or similar frameworks unless a concrete requirement appears that cannot be reasonably solved with the existing stack.

Prefer:

Python + Ollama + Pydantic

over introducing an orchestration framework prematurely.

The project should demonstrate understanding of the underlying AI workflow rather than hiding it behind a framework.

---

## 7. Ollama Rules

Ollama is the local LLM inference layer.

Application code must not directly scatter Ollama calls throughout the codebase.

Use a dedicated abstraction such as:

```text
services/
    ollama_client.py

```

The Ollama model must be configurable.

Do not hardcode a model name throughout the application.

Ollama-dependent code must have clear handling for:

* Ollama unavailable
* Model unavailable
* Timeout
* Invalid response
* Invalid structured output

Unit tests must not require Ollama to be running.

Use mocks/fakes for deterministic unit tests.

Integration tests may require a running Ollama instance and must be clearly separated.

---

## 8. Structured LLM Output

LLM output must use Pydantic models wherever practical.

Do not parse important application state from arbitrary prose.

Prefer:

```text
Ollama
   |
   v
Structured JSON
   |
   v
Pydantic
   |
   v
Application

```

over:

```text
Ollama
   |
   v
Free-form text
   |
   v
Regex everywhere

```

Validation failures must be explicit.

Do not silently accept malformed model output.

---

## 9. Prompting Rules

The project uses a concise "Caveman-style" internal prompting strategy.

Purpose:

* Reduce unnecessary generation.
* Keep instructions precise.
* Reduce context bloat.
* Improve local inference efficiency.
* Reduce ambiguity.

Caveman style is an internal processing strategy.

It must NOT cause the final resume to contain broken English.

Example internal instruction:

* Be concise.
* No filler.
* Use only source facts.
* Do not invent experience.
* Return requested schema only.

Final resume content must remain professional.

---

## 10. Document Processing Rules

Docling is the primary document ingestion/parsing layer.

Supported inputs should be added incrementally.

Initial target:

* PDF
* Plain text

Future support:

* DOCX
* Markdown
* Job description URLs

Document parsing must be isolated from:

* UI
* LLM logic
* Matching logic
* PDF generation

The parser should produce normalized internal models.

---

## 11. Domain Layer Rules

Business/domain models must not depend on:

* Streamlit
* FastAPI
* Ollama SDK
* Database implementation
* UI implementation

Prefer typed models.

Use:

* Pydantic
* dataclasses
* enums where appropriate

Keep domain models small and explicit.

---

## 12. Matching Rules

The project will use multiple matching strategies.

Deterministic matching:

Used for:

* Exact skill matches
* Keyword presence
* Requirement counts
* Deterministic score calculation

Semantic matching:

Used for:

* Similar concepts
* Related skills
* Equivalent phrasing
* Requirement-to-evidence similarity

Do not replace deterministic matching with semantic matching.

Both should remain independently observable.

---

## 13. Score Calculation Rules

The ATS-style score must be calculated by application code.

The LLM must not decide the final numerical score.

Every score should be explainable.

For example:

* Required skills: 10
* Matched skills: 8
* Missing skills: 2
* Keyword score: 80%

If semantic scoring is later introduced, document exactly how the final score is calculated.

Do not hide scoring logic inside prompts.

---

## 14. Evidence and Grounding

Generated recommendations and rewritten bullets should eventually support evidence references.

Example:

```text
Generated bullet
      |
      v
Source resume section
      |
      v
Source resume bullet

```

The application should be able to answer:

Where did this generated statement come from?

The system should prefer transformation of existing evidence over generation of new claims.

---

## 15. Testing Rules

Every new business logic feature should have tests.

At minimum:

* Unit tests for deterministic logic.
* Validation tests for Pydantic models.
* Parser tests.
* Matching tests.
* Error-handling tests.

Keep external-service tests separate.

Tests should be:

* deterministic
* isolated
* readable
* fast

Do not make the entire test suite depend on:

* Ollama
* Internet access
* external APIs
* GPU
* personal files

unless explicitly marked as integration tests.

---

## 16. Code Quality

Use:

* Type hints
* Small functions
* Clear names
* Explicit error handling
* pathlib
* dependency injection where useful

Avoid:

* Giant functions
* Giant modules
* Global mutable state
* Hidden network requests
* Hardcoded paths
* Hardcoded personal data
* Magic numbers
* Duplicate business logic

Keep UI code thin.

Business logic belongs in services/domain modules.

---

## 17. Dependency Rules

Do not add dependencies casually.

Before adding a dependency:

* Check whether the standard library can solve it.
* Check whether an existing dependency already provides the functionality.
* Confirm the dependency is actually required.
* Keep the dependency isolated if possible.

Do not introduce an entire framework to solve a small problem.

---

## 18. Configuration

Configuration must be externalized.

Use environment variables/configuration for:

* Ollama host
* Ollama model
* Application environment
* Database location
* Optional feature flags

Never hardcode:

* API keys
* tokens
* passwords
* personal paths
* personal information

Provide:

`.env.example`

but never commit `.env`.

---

## 19. Git Rules

Use small logical commits.

Preferred examples:

* `feat: add document domain models`
* `feat: add Docling PDF parser`
* `test: add document parser fixtures`
* `feat: add deterministic skill matcher`
* `feat: add Ollama client`
* `feat: add structured LLM analysis`

Avoid giant commits such as:

* `feat: build entire application`

Do not commit:

* `.venv/`
* `.env`
* personal documents
* model files
* generated personal PDFs
* local databases containing private data
* cache directories

---

## 20. Incremental Development Rules

Tasks are defined in `TASKS.md`.

Only implement the requested task.

Do not automatically implement future tasks.

Before coding:

* Read project instructions.
* Inspect current repository.
* Inspect related code.
* Understand existing tests.

After coding:

* Run relevant tests.
* Run linting.
* Run type checking when appropriate.
* Report changes.
* Report test results.
* Report unresolved issues.

Then STOP.

Do not continue into the next task unless explicitly asked.

---

## 21. Architecture Change Rules

Do not change architecture silently.

If a task appears to require a significant architecture change:

* Stop.
* Explain the limitation.
* Explain the proposed change.
* Explain alternatives.
* Wait for approval.

Do not introduce:

* Redis
* Kafka
* Celery
* Kubernetes
* Cloud databases
* external LLM APIs

without a concrete requirement and explicit approval.

---

## 22. Personal Data Rules

Never copy personal information from a real resume into:

* tests
* source code
* README
* screenshots
* examples
* logs
* fixtures

Use sanitized placeholders.

Example:

* Jane Doe
* jane@example.com
* Example Company

instead of real user information.

---

## 23. Documentation Rules

Update documentation when behavior changes.

Important documentation:

* `README.md`
* `ARCHITECTURE.md`
* `CHANGELOG.md`
* setup instructions
* local Ollama instructions
* testing instructions

Do not claim a feature works unless it has been implemented and tested.

---

## 24. Definition of Done

A task is complete when:

* Requested functionality is implemented.
* Existing functionality still works.
* Relevant tests pass.
* New business logic has tests.
* Code passes relevant linting.
* Type errors are addressed where applicable.
* Documentation is updated if necessary.
* No unrelated functionality was changed.
* No personal data or secrets were introduced.

Stop after the requested task is complete.
