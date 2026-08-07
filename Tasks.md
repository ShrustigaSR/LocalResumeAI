# `TASKS.md`

# LocalResumeAI Task Plan

## How to Use This File

Tasks must be completed incrementally.

Rules:

1. Implement one task at a time.
2. Do not implement future tasks automatically.
3. Read `AGENTS.md`, `PROJECT_CONTEXT.md`, and `ARCHITECTURE.md` before every task.
4. Inspect the current repository before modifying it.
5. Add tests for new business logic.
6. Run relevant checks.
7. Update this file only when a task is actually completed.
8. Do not mark a task complete if it has not been tested.
9. Keep commits small and logical.

---

# Phase 0 — Repository Foundation

## T001 — Initialize Python Project

* **Status:** DONE
* **Goal:** Create the initial Python project.
* **Requirements:**
* Python 3.12+
* Create `pyproject.toml`
* Configure project metadata
* Configure source package
* Configure pytest
* Configure ruff


* **Acceptance criteria:**
* Project can be installed locally.
* Pytest runs successfully.
* Ruff runs successfully.
* No application logic yet.



---

## T002 — Create Initial Repository Structure

* **Status:** DONE
* **Create:**
```text
app/
    domain/
    services/
    infrastructure/
    ui/

prompts/

tests/
    unit/
    integration/
    fixtures/

evaluation/
templates/
docs/

```


* **Acceptance criteria:**
* Structure exists.
* Python packages are importable.
* No unnecessary implementation is added.



---

## T003 — Add Type Checking

* **Status:** DONE
* **Add mypy configuration.**
* **Acceptance criteria:**
* Mypy runs.
* Initial project code passes.
* Configuration is documented.



---

## T004 — Add Pre-commit

* **Status:** DONE
* **Configure pre-commit for:**
* ruff
* formatting
* basic repository checks


* **Acceptance criteria:**
* `uv run pre-commit run --all-files` works.



---

## T005 — Add Basic CI

* **Status:** TODO
* **Create:**
```text
.github/workflows/ci.yml

```


* **CI should run:**
* pytest
* ruff
* mypy


* **Acceptance criteria:**
* Workflow executes on push/pull request.
* No secrets required.



---

# Phase 1 — Domain Models

## T010 — Create Document Model

* **Status:** TODO
* **Goal:** Create a normalized document representation.
* **Must support:**
* document ID
* source filename
* document type
* sections
* paragraphs
* metadata


* **Note:** Do not implement Docling integration yet.
* **Acceptance criteria:**
* Typed model exists.
* Unit tests exist.
* No UI dependency.



---

## T011 — Create Resume Model

* **Status:** TODO
* **Goal:** Create a normalized resume model.
* **Initial fields:**
* metadata
* summary
* skills
* experience
* education
* certifications
* projects


* **Acceptance criteria:**
* Model validates correctly.
* Invalid structures fail validation.
* Unit tests exist.



---

## T012 — Create Job Description Model

* **Status:** TODO
* **Goal:** Create `JobDescription`.
* **Fields should include:**
* title
* company
* summary
* required skills
* preferred skills
* responsibilities
* qualifications
* raw content


* **Acceptance criteria:**
* Model validates.
* Unit tests exist.



---

## T013 — Create Skill Model

* **Status:** TODO
* **Goal:** Create normalized skill representation.
* **Potential fields:**
* name
* normalized_name
* category
* source
* confidence


* **Note:** Do not implement AI extraction yet.

---

## T014 — Create Analysis Models

* **Status:** TODO
* **Goal:** Create models for:
* skill matches
* missing skills
* analysis
* recommendations
* evidence


* **Acceptance criteria:**
* Models are independent of Ollama.
* Unit tests exist.



---

# Phase 2 — Document Processing

## T020 — Add Docling Dependency

* **Status:** TODO
* **Goal:** Add Docling.
* **Acceptance criteria:**
* Dependency installs.
* Existing tests still pass.



---

## T021 — Implement Docling Parser Interface

* **Status:** TODO
* **Goal:** Create a parser abstraction.
* **Example concept:** `DocumentParser`
* **Note:** Docling-specific code should remain behind this abstraction.
* **Acceptance criteria:**
* Interface exists.
* Domain code does not depend directly on Docling.



---

## T022 — Implement PDF Parser

* **Status:** TODO
* **Goal:** Implement PDF parsing using Docling.
* **Input:** `Path`
* **Output:** Normalized Document
* **Acceptance criteria:**
* Sample PDF can be parsed.
* Structure is preserved where practical.
* Errors are handled clearly.



---

## T023 — Add Sanitized Resume Fixture

* **Status:** TODO
* **Goal:** Add a synthetic resume fixture.
* **Note:** Do not use a real personal resume.
* **Fixture should contain:**
* Python
* SQL
* AWS
* Snowflake
* ETL experience
* Education
* Certifications



---

## T024 — Add Sanitized Job Description Fixture

* **Status:** TODO
* **Goal:** Create a synthetic Data Engineer job description.
* **Include:**
* Python
* SQL
* AWS
* Snowflake
* ETL
* Docker
* Airflow
* Kafka


* **Note:** This allows matched and missing skill scenarios.

---

## T025 — Add Parser Tests

* **Status:** TODO
* **Test:**
* successful parsing
* missing file
* unsupported file
* empty document
* malformed document



---

# Phase 3 — Resume and JD Extraction

## T030 — Implement Resume Extraction

* **Status:** TODO
* **Goal:** Convert normalized document content into the Resume model.
* **Rules:** Do not use Ollama yet. Use deterministic extraction where practical.
* **Acceptance criteria:**
* Resume fixture becomes a valid Resume model.
* Tests exist.



---

## T031 — Implement Job Description Extraction

* **Status:** TODO
* **Goal:** Convert normalized document into `JobDescription`.
* **Rules:** Do not use Ollama yet unless deterministic extraction is clearly insufficient.

---

## T032 — Implement Skill Normalization

* **Status:** TODO
* **Goal:** Create deterministic normalization.
* **Examples:**
* `Postgres` $\rightarrow$ `postgresql`
* `PostgreSQL` $\rightarrow$ `postgresql`


* **Acceptance criteria:**
* Normalization is deterministic.
* Tests cover aliases.
* Original source term remains available where appropriate.



---

## T033 — Implement Resume Skill Extraction

* **Status:** TODO
* **Goal:** Extract skills from the normalized resume.
* **Rules:** Initial implementation should be deterministic. Do not use an LLM.

---

## T034 — Implement Job Skill Extraction

* **Status:** TODO
* **Goal:** Extract job requirements and skills.
* **Rules:** Initial implementation should be deterministic where practical.

---

# Phase 4 — Deterministic Matching

## T040 — Implement Exact Skill Matcher

* **Status:** TODO
* **Input:**
* Resume skills
* Job skills


* **Output:** Matched / Missing
* **Acceptance criteria:**
* Case-insensitive matching.
* Normalized matching.
* Tests for aliases.
* Tests for missing skills.



---

## T041 — Implement Match Result Model

* **Status:** TODO
* **Represent:**
* skill
* resume_evidence
* job_requirement
* match_type



---

## T042 — Implement Deterministic ATS Score

* **Status:** TODO
* **Initial formula:**

$$\frac{\text{matched required skills}}{\text{total required skills}} \times 100$$

* **Acceptance criteria:**
* Score is calculated in Python.
* LLM is not involved.
* Edge cases are tested.



---

## T043 — Add Matching Tests

* **Status:** TODO
* **Test:**
* 100% match
* 0% match
* partial match
* duplicate skills
* aliases
* empty requirements



---

# Phase 5 — Initial Streamlit UI

## T050 — Add Streamlit

* **Status:** TODO
* **Goal:** Add Streamlit dependency.

---

## T051 — Create Upload Page

* **Status:** TODO
* **Goal:** UI should allow:
* Resume upload
* Job description upload


* **Note:** No LLM yet.

---

## T052 — Display Parsed Documents

* **Status:** TODO
* **Goal:** Show:
* Resume sections
* Job description sections


* **Note:** This is primarily a debugging/verification UI.

---

## T053 — Display Skill Matches

* **Status:** TODO
* **Goal:** Show:
* Matched skills
* Missing skills
* ATS score



---

## T054 — Add UI Error Handling

* **Status:** TODO
* **Goal:** Handle:
* Invalid files
* Empty files
* Parser errors
* Invalid documents


* **Note:** Do not expose stack traces to normal users.

---

# Phase 6 — Ollama Integration

## T060 — Add Ollama Dependency

* **Status:** TODO
* **Goal:** Add the official Python client.
* **Note:** Do not implement analysis yet.

---

## T061 — Create Ollama Client Abstraction

* **Status:** TODO
* **Goal:** Create `OllamaClient`.
* **Responsibilities:**
* model configuration
* request
* response handling
* errors


* **Acceptance criteria:**
* Model name configurable.
* Ollama host configurable.
* Tests use mocks.



---

## T062 — Add Ollama Health Check

* **Status:** TODO
* **Goal:** Provide a way to determine whether Ollama is available.
* **The UI should eventually show:**
* `Ollama: Available` / `Model: <configured model>`
* or `Ollama: Unavailable`



---

## T063 — Create Prompt Loader

* **Status:** TODO
* **Goal:** Load prompts from `prompts/`.
* **Note:** Prompts must not be hardcoded into service logic.

---

# Phase 7 — Structured LLM Analysis

## T070 — Create LLM Analysis Schema

* **Status:** TODO
* **Goal:** Create Pydantic models for:
* matched skills
* missing skills
* recommendations
* rewritten bullets
* evidence



---

## T071 — Implement Structured Ollama Output

* **Status:** TODO
* **Goal:** Use structured output/schema support.
* **Acceptance criteria:**
* Response is validated by Pydantic.
* Invalid output is handled.
* No arbitrary parsing of prose.



---

## T072 — Implement Job Requirement Analysis

* **Status:** TODO
* **Goal:** Use Ollama to analyze a job description.
* **Prompt requirements:**
* concise
* no filler
* no invented requirements
* structured output



---

## T073 — Implement Resume Analysis

* **Status:** TODO
* **Goal:** Use Ollama to interpret resume content.
* **Rule:** It must only use supplied resume facts.

---

## T074 — Implement Grounded Recommendations

* **Status:** TODO
* **Goal:** Generate recommendations based on:
* Resume
* Job Description
* Deterministic Matching



---

## T075 — Implement Bullet Rewriting

* **Status:** TODO
* **Goal:** Rewrite existing resume bullets.
* **Requirements:**
* preserve facts
* preserve metrics
* preserve technologies
* do not invent achievements
* professional final output
* concise internal prompting



---

# Phase 8 — Hallucination Prevention

## T080 — Create Source Evidence Model

* **Status:** TODO
* **Goal:** Represent:
* source document
* source section
* source text



---

## T081 — Implement Supported-Claim Validation

* **Status:** TODO
* **Goal:** Check whether generated claims can be traced to source evidence.

---

## T082 — Detect Unsupported Technologies

* **Status:** TODO
* **Goal:** If generated output mentions a technology absent from source evidence, flag it.
* **Example:**
* **Generated:** Kafka pipeline
* **Source:** No Kafka evidence
* **Result:** Unsupported claim



---

## T083 — Add Hallucination Tests

* **Status:** TODO
* **Goal:** Create tests where the JD contains skills not present in the resume. Ensure those skills are not inserted into generated experience.

---

# Phase 9 — Semantic Matching

## T090 — Add sentence-transformers

* **Status:** TODO
* **Goal:** Add embedding dependency. Keep model configurable.

---

## T091 — Implement Embedding Service

* **Status:** TODO
* **Goal:** Create an abstraction for embeddings. Do not couple the rest of the application to the embedding library.

---

## T092 — Implement Semantic Matcher

* **Status:** TODO
* **Input:**
* Job requirement
* Resume evidence


* **Output:** similarity score

---

## T093 — Combine Keyword and Semantic Results

* **Status:** TODO
* **Goal:** Produce a combined analysis. Keep `keyword_match` and `semantic_match` separately observable.

---

## T094 — Evaluate Semantic Matching

* **Status:** TODO
* **Goal:** Create a small evaluation dataset.
* **Measure:**
* obvious matches
* obvious non-matches
* related concepts
* unrelated concepts



---

# Phase 10 — Evidence Tracking

## T100 — Link Requirements to Evidence

* **Status:** TODO
* **Goal:** Each relevant job requirement should be able to reference resume evidence.

---

## T101 — Link Generated Bullets to Source

* **Status:** TODO
* **Goal:** Each rewritten bullet should include:
* source section
* source bullet
* supporting requirements



---

## T102 — Display Evidence in UI

* **Status:** TODO
* **Goal:** Allow the user to inspect:
```text
Generated recommendation
        ↓
Source resume evidence

```



---

# Phase 11 — SQLite Persistence

## T110 — Add SQLite

* **Status:** TODO
* **Goal:** Add local SQLite persistence.

---

## T111 — Create Resume Repository

* **Status:** TODO
* **Goal:** Persist resume versions.

---

## T112 — Create Job Repository

* **Status:** TODO
* **Goal:** Persist job descriptions.

---

## T113 — Create Analysis Repository

* **Status:** TODO
* **Goal:** Persist analysis results.

---

## T114 — Add Resume Versioning

* **Status:** TODO
* **Goal:** Support:
```text
Base Resume
   |
   +--- Job A
   +--- Job B
   +--- Job C

```



---

# Phase 12 — RenderCV

## T120 — Add RenderCV

* **Status:** TODO
* **Goal:** Add dependency.

---

## T121 — Create Resume YAML Generator

* **Status:** TODO
* **Goal:** Convert structured resume data into RenderCV-compatible YAML.

---

## T122 — Generate Resume PDF

* **Status:** TODO
* **Goal:** Generate PDF from structured resume data.

---

## T123 — Generate Tailored Resume

* **Status:** TODO
* **Workflow:**
```text
Base Resume
+
Optimization
↓
Tailored Resume Model
↓
RenderCV
↓
PDF

```



---

## T124 — Add PDF Download to UI

* **Status:** TODO
* **Goal:** Allow the user to download generated output.

---

# Phase 13 — FastAPI

## T130 — Create FastAPI Application

* **Status:** TODO
* **Goal:** Create backend application. Do not duplicate business logic from existing services.

---

## T131 — Add Health Endpoint

* **Status:** TODO
* **Goal:** Create `GET /health`.

---

## T132 — Add Document Endpoint

* **Status:** TODO
* **Goal:** Create API endpoint for document processing.

---

## T133 — Add Analysis Endpoint

* **Status:** TODO
* **Goal:** Create API endpoint for resume/JD analysis.

---

## T134 — Add Optimization Endpoint

* **Status:** TODO
* **Goal:** Create API endpoint for resume optimization.

---

## T135 — Connect Streamlit to FastAPI

* **Status:** TODO
* **Goal:** Move appropriate workflow orchestration behind FastAPI. Keep domain/services reusable.

---

# Phase 14 — AI Evaluation

## T140 — Create Evaluation Dataset

* **Status:** TODO
* **Goal:** Create sanitized cases covering:
* strong match
* weak match
* partial match
* missing technologies
* semantically similar skills
* hallucination scenarios



---

## T141 — Implement Skill Extraction Metrics

* **Status:** TODO
* **Measure:**
* precision
* recall



---

## T142 — Implement Hallucination Metric

* **Status:** TODO
* **Goal:** Measure unsupported generated claims.

---

## T143 — Implement JSON Validity Metric

* **Status:** TODO
* **Goal:** Measure structured-output success rate.

---

## T144 — Implement Latency Measurement

* **Status:** TODO
* **Measure:**
* prompt processing time
* generation time
* total analysis time



---

## T145 — Compare Local Models

* **Status:** TODO
* **Goal:** Benchmark at least two models.
* **Evaluate:**
* accuracy
* JSON reliability
* hallucination rate
* latency
* output quality


* **Note:** Document results.

---

# Phase 15 — Testing and Quality

## T150 — Increase Unit Test Coverage

* **Status:** TODO
* **Goal:** Cover core domain and service logic.

---

## T151 — Add Integration Test Suite

* **Status:** TODO
* **Test:**
```text
Document → Parser → Analysis

```



---

## T152 — Add Ollama Integration Tests

* **Status:** TODO
* **Goal:** Separate model-dependent tests from normal tests.

---

## T153 — Add End-to-End Test

* **Status:** TODO
* **Test:**
```text
Resume + JD
↓
Analysis
↓
Optimization
↓
Generated output

```


* **Note:** Use sanitized fixtures.

---

# Phase 16 — Docker

## T160 — Create Dockerfile

* **Status:** TODO
* **Goal:** Containerize application.

---

## T161 — Create Docker Compose

* **Status:** TODO
* **Goal:** Create local multi-service configuration if needed.
* **Potential services:**
* app
* ollama



---

## T162 — Document Docker Workflow

* **Status:** TODO
* **Document:**
* build
* run
* stop
* logs
* configuration



---

# Phase 17 — GitHub Engineering

## T170 — Improve GitHub Actions

* **Status:** TODO
* **Goal:** CI should run:
* pytest
* ruff
* mypy



---

## T171 — Add Build Validation

* **Status:** TODO
* **Goal:** Ensure application builds successfully.

---

## T172 — Add Security Checks

* **Status:** TODO
* **Goal:** Add appropriate dependency/security scanning. Do not introduce unnecessary tools.

---

# Phase 18 — Documentation

## T180 — Create README

* **Status:** TODO
* **README must contain:**
* project overview
* architecture
* features
* setup
* Ollama setup
* local usage
* testing
* Docker
* screenshots
* limitations
* future work



---

## T181 — Add Architecture Diagram

* **Status:** TODO
* **Goal:** Add a clean architecture diagram.

---

## T182 — Add Demo Screenshots

* **Status:** TODO
* **Goal:** Use sanitized sample data only.

---

## T183 — Add Model Evaluation Results

* **Status:** TODO
* **Goal:** Document actual measured results. Do not fabricate metrics.

---

## T184 — Add CHANGELOG

* **Status:** TODO
* **Goal:** Track meaningful project changes.

---

# Phase 19 — Public Demo

## T190 — Prepare Sanitized Demo

* **Status:** TODO
* **Goal:** Create:
* sample resume
* sample job description


* **Note:** No personal information.

---

## T191 — Prepare Hosted Demo

* **Status:** TODO
* **Goal:** Evaluate a free hosting option. The public demo should not require the user's private Ollama setup.

---

## T192 — Add Demo Documentation

* **Status:** TODO
* **Document:**
* Hosted demo + Local full version
* Explain privacy differences.



---

# Phase 20 — Final Project Review

## T200 — Security Review

* **Status:** TODO
* **Check:**
* secrets
* personal data
* external calls
* file handling
* logging
* temporary files



---

## T201 — Architecture Review

* **Status:** TODO
* **Check:**
* separation of concerns
* unnecessary dependencies
* duplicate logic
* coupling
* error handling



---

## T202 — AI Safety Review

* **Status:** TODO
* **Verify:**
* no fabricated experience
* no fabricated technologies
* grounded rewriting
* evidence tracking
* deterministic scoring



---

## T203 — Reproducibility Review

* **Status:** TODO
* **Verify another developer can:**
* Clone repo.
* Install dependencies.
* Install Ollama.
* Download configured model.
* Run tests.
* Start application.
* Analyze sample resume.
* Generate sample output.



---

## T204 — Final Portfolio Review

* **Status:** TODO
* **README should clearly communicate:**
* Problem $\rightarrow$ Architecture $\rightarrow$ Engineering decisions $\rightarrow$ AI decisions $\rightarrow$ Evaluation $\rightarrow$ Results $\rightarrow$ Limitations $\rightarrow$ Future work


* **Note:** Do not describe the project as merely an "AI resume generator." The project should be presented as a:
> Privacy-first local AI system for document ingestion, structured extraction, deterministic and semantic job matching, grounded LLM optimization, evidence tracking, and resume generation.



---
