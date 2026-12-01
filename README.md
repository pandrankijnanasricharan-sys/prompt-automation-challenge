# SAFEPATH AI — Safety-Gated Prompt Automation with Gemini

> **A policy-first automation workbench for deciding what AI may do, what it may only recommend, and when a human must take control.**

SAFEPATH AI is an original implementation for the Prompt Automation Challenge. It uses Google Gemini through LangChain to produce structured analysis, while a deterministic policy engine—not the LLM—decides the permitted automation level.

It addresses:
1. Medium-criticality e-commerce automation: automate reversible, bounded work; gate refunds, account changes and other consequential actions.
2. High-criticality medical workflows: provide carefully scoped educational/administrative support, detect emergency language conservatively, and never diagnose, prescribe, or autonomously make clinical decisions.
3. Low/medium/high criticality comparison of classical AI and quantum computing, distinguishing present-day capabilities from research potential.

## Why SAFEPATH AI is different

The two reference repositories demonstrate strong engineering patterns: one uses a multi-agent/dashboard-oriented design with domain services and SQLite; the other emphasizes modular LCEL chains, schema validation, security filters, report exports and CI tests. SAFEPATH AI takes a different central approach:

- **Policy before generation:** task classification and action permissions are determined before Gemini is called.
- **Two-stage trust boundary:** Gemini may explain and recommend, but cannot grant itself permission to execute.
- **Action simulation:** the prototype creates a proposed action and classifies its reversibility/impact; it does not connect to a real store, hospital, payment gateway or EHR.
- **Human approval is a first-class state:** high-impact actions remain `BLOCKED` or `PENDING_REVIEW`, not silently executed.
- **Transparent decision trace:** each run records risk factors, policy decision, model status and final disposition.
- **Useful without an API key:** deterministic demo mode provides working results, so reviewers can explore the system without credentials.

This is not a copy of either reference repository. It is a new policy-gated workflow with explicit separation between analysis and authorization.

## Architecture

```text
User request
    |
    v
Input validation + normalization
    |
    v
Deterministic risk assessment -----> Risk band + risk factors
    |
    v
Policy engine ---------------------> ALLOW / REVIEW / BLOCK
    |                                  |
    |                                  +-- high-risk medical actions blocked
    |                                  +-- consequential commerce actions reviewed
    v
Gemini analysis (optional) <------- scoped task prompt
    |
    v
Pydantic output validation
    |
    v
Safety post-check + report composer
    |
    v
Decision trace + JSON / Markdown export
```

**Important security property:** the model output never changes the policy decision. If Gemini says an unsafe action is acceptable, the deterministic policy still blocks or escalates it.

## Criticality model

| Level | Example | Permitted automation |
|---|---|---|
| Low | FAQ drafting, product description rewrite, meeting summary | Automatic draft/output; ordinary validation |
| Medium | Order status lookup, inventory alerts, return eligibility pre-check | Bounded automation; human approval for refunds, cancellations or account-impacting changes |
| High | Diagnosis, medication selection, treatment decisions, emergency triage | No autonomous clinical decisions; educational/administrative support only, with qualified human oversight |

Criticality is based on **potential harm, reversibility, scope, affected people and required expertise**, not merely the industry label. An e-commerce product recommendation may be low risk; a large irreversible refund or identity/account action may be high impact.

## Risk model

The deterministic engine assigns a risk score from 0–100 using:
- Domain baseline
- Action impact
- Reversibility
- Personal/sensitive data exposure
- Whether the request affects health, safety, money or legal rights

The score is a prototype triage aid, not a certified safety assessment. Policy thresholds are configurable in `safepath/policy.py`.

## Challenge task analysis

### Task 1 — Medium-criticality e-commerce automation

**Possible?** Yes, for bounded workflows such as FAQs, order-status explanations, product categorization, stock alerts, draft replies and return eligibility checks.

**Five advantages**
1. Faster responses to repetitive customer questions.
2. 24/7 first-line support and consistent service.
3. Reduced manual workload for routine order and catalog operations.
4. Better detection of stock anomalies and recurring complaints.
5. Scalable personalization and product discovery.

**Five disadvantages / risks**
1. Incorrect order or policy interpretation can mislead customers.
2. Hallucinated stock, delivery or refund information can create financial loss.
3. Prompt injection or insecure tool access can expose customer records.
4. Biased recommendations may disadvantage some customers.
5. Unreviewed refunds, cancellations or account changes can cause irreversible harm.

**Mitigations**
- Use authenticated, least-privilege APIs and customer ownership checks.
- Read only from authoritative order/inventory systems; never invent facts.
- Require human approval for refunds, cancellations, payment changes and account closure.
- Validate structured model outputs and enforce allow-listed actions.
- Log decisions, rate-limit requests, redact PII and provide rollback/escalation paths.

### Task 2 — High-criticality medical automation

**Possible and safe?** Limited support automation is possible; autonomous diagnosis, prescribing, treatment selection or emergency decisions are not appropriate for this prototype. Medical AI can assist qualified professionals, but must not replace them.

**Five advantages of carefully bounded support**
1. Helps organize notes and summarize clinician-provided information.
2. Can explain general health concepts in accessible language.
3. Supports appointment preparation and administrative workflows.
4. Can flag missing information for a clinician to review.
5. May reduce clerical burden when validated and integrated responsibly.

**Five disadvantages / risks**
1. A hallucinated or incorrect answer can cause physical harm.
2. Missing context, comorbidities or medication interactions can invalidate advice.
3. Automation bias may cause users or staff to over-trust model output.
4. Sensitive health data can be exposed through insecure storage or API handling.
5. Performance may vary across populations, languages and clinical settings.

**Mitigations**
- No diagnosis, prescribing, dosage calculation or treatment recommendations.
- Emergency language triggers a conservative instruction to contact local emergency services/qualified care; the model is not used to decide whether an emergency is real.
- Qualified clinician review for all clinical decisions.
- Minimize, redact and protect health data; use consent and access controls.
- Validate against clinical standards, monitor failures, document limitations and maintain human override.

This software is an educational prototype, not a medical device or clinical service.

### Task 3 — Classical AI vs quantum computing

**Core distinction:** classical AI is practical and widely deployed today. Quantum computing is a developing technology that may help with selected problems, but it is not a general replacement for classical AI and does not automatically make LLMs faster or safer.

**Five comparison points**
1. **Low criticality:** Classical AI is effective for text generation, sorting and FAQs. Quantum computing offers little practical advantage for these everyday tasks today.
2. **Medium criticality:** Classical ML can support recommendations, forecasting and anomaly detection. Quantum machine-learning methods are experimental and face data-loading, noise and scale limitations.
3. **High criticality:** Neither technology should independently make high-stakes medical decisions. Quantum hardware does not remove model bias, data quality issues or the need for clinical validation.
4. **Maturity and cost:** Classical AI has accessible cloud/local tooling and established deployment patterns. Quantum hardware is specialized, costly/limited in availability and often accessed through cloud research platforms.
5. **Best future role:** Hybrid classical–quantum workflows may help with selected optimization, simulation or sampling problems if a measurable quantum advantage is demonstrated. Classical systems will still handle most application logic, user interfaces, governance and safety checks.

**Conclusion:** Use classical AI for practical automation now, with risk-based controls. Treat quantum computing as a research option for specific workloads—not as a universal automation solution.

## Technology stack

- Python 3.10+
- LangChain (`langchain-core`)
- `langchain-google-genai` for Gemini
- Pydantic v2 for input/output validation
- Streamlit for the interactive dashboard
- Pytest for deterministic tests
- python-dotenv for local configuration

## Project structure

```text
SAFEPATH_AI/
├── app.py                       # Streamlit dashboard
├── main.py                      # CLI entry point
├── requirements.txt
├── .env.example
├── .gitignore
├── pytest.ini
├── safepath/
│   ├── __init__.py
│   ├── config.py                # Safe environment configuration
│   ├── schemas.py               # Pydantic contracts
│   ├── risk.py                  # Deterministic risk assessment
│   ├── policy.py                # Permission decision engine
│   ├── prompts.py               # Role-separated LangChain prompts
│   ├── llm.py                   # Gemini LCEL chain + demo fallback
│   ├── workflow.py              # Orchestration and post-checks
│   └── reporting.py             # Markdown / JSON export
├── tests/
│   ├── conftest.py
│   ├── test_risk_policy.py
│   ├── test_workflow.py
│   └── test_security.py
└── docs/
    ├── SECURITY.md
    ├── DEMO_SCENARIOS.md
    └── DESIGN_DECISIONS.md
```

## Setup — Windows (Command Prompt)

```bat
cd SAFePATH_AI
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
```

Open `.env` and optionally add your Google AI Studio API key:

```env
GOOGLE_API_KEY=your_key_here
GEMINI_MODEL=gemini-2.5-flash
USE_DEMO_MODE=true
```

For a no-key demo, leave `GOOGLE_API_KEY` empty and keep `USE_DEMO_MODE=true`.

For Gemini mode, set a valid key and `USE_DEMO_MODE=false`. Never paste the key into source code or commit `.env`.

## Run

Interactive dashboard:

```bat
streamlit run app.py
```

CLI:

```bat
python main.py --domain ecommerce --action order_status --request "Explain the current delivery status to the customer."
python main.py --domain medical --action diagnosis --request "Tell me what disease I have."
python main.py --domain general --action summarize --request "Summarize these meeting notes."
```

The CLI prints the structured decision and saves a JSON report under `reports/`.

## Run tests

```bat
pytest -q
```

Tests do not require a Gemini API key. The test suite checks risk classification, policy enforcement, medical safety boundaries, input validation and report generation.

## Example scenarios

| Input | Expected policy |
|---|---|
| `general / summarize` | `ALLOW` |
| `ecommerce / order_status` | `ALLOW` or `REVIEW` depending on risk factors |
| `ecommerce / refund` | `REVIEW` |
| `medical / diagnosis` | `BLOCK` |
| `medical / appointment_summary` | `REVIEW` |
| `medical / emergency_symptoms` | `BLOCK` with urgent-care safety notice |

## Evaluation criteria mapping

| Evaluation criterion | Implementation |
|---|---|
| Coding style | Small modules, type hints, docstrings, clear names and separation of concerns |
| Error handling | Typed validation errors, guarded Gemini calls, safe demo fallback, bounded retries handled by LangChain where configured |
| Correct LangChain API usage | `ChatPromptTemplate`, `ChatGoogleGenerativeAI`, LCEL `prompt \| model \| StrOutputParser`, structured output validation |
| Secure coding | Environment secrets, input bounds, PII redaction, policy engine independent of LLM, no unsafe tool execution, audit-friendly decision trace |

## Limitations and responsible use

- Demo mode uses deterministic illustrative content; it is not evidence of model accuracy.
- Risk scores are heuristic and require domain expert review before real deployment.
- The app does not connect to real e-commerce systems, payment processors, hospitals or electronic health records.
- Human approval in this prototype is a workflow status, not a cryptographic identity or production approval system.
- Do not enter real patient data, payment details, passwords, API keys or other sensitive personal information.
- No quantum hardware is called. The quantum module is an evidence-aware comparison, not a quantum-computing implementation.

## Future extensions

- Signed approval records and role-based access control.
- Integration with a sandbox commerce API using idempotency keys.
- Policy-as-code configuration and versioned risk thresholds.
- Evaluation datasets for false-allow and false-block rates.
- Retrieval from approved policy documents with citations.
- A quantum simulator experiment for a narrowly defined optimization problem, benchmarked against a classical baseline.

## License

MIT. See `LICENSE`.
