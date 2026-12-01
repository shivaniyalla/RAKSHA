# RAKSHA — AI Agent Permission & Security Governor

> **Let AI Act. RAKSHA Decides.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![Status](https://img.shields.io/badge/Project-Active-success)

## Overview

As AI agents become capable of interacting with databases, files, APIs, and external tools, controlling their permissions and actions becomes increasingly important.

**RAKSHA** is a runtime security and permission governance system designed to evaluate AI agent actions before execution.

It acts as an intermediary between an AI agent and the execution environment, checking permissions, data provenance, suspicious instructions, and action risk before deciding whether a request should be allowed, denied, or sent for human approval.

The goal is to make AI agent execution more controlled, transparent, and auditable.

## Key Features

- **Permission Management:** Enforces least-privilege access and default-deny authorization.
- **Data Provenance:** Tracks the origin of inputs, including trusted users, uploaded files, web content, and system sources.
- **Prompt Injection Detection:** Identifies suspicious instructions and common jailbreak patterns.
- **Risk Assessment:** Evaluates action risk based on request context, resource sensitivity, and action characteristics.
- **Human-in-the-Loop Approval:** Routes selected high-risk requests for human review.
- **Fail-Closed Handling:** Designed to deny requests when safe evaluation cannot be completed.
- **Payload Protection:** Enforces a maximum request payload size of 64 KB.
- **Audit Logging:** Records requests, decisions, and execution-related events in SQLite.
- **Monitoring:** Provides metrics, system health information, and security alerts.

## System Architecture

RAKSHA follows a layered request evaluation process.

```mermaid
flowchart TD
    A[AI Agent] --> B[Action Request]
    B --> C[RAKSHA Governor]

    subgraph Security Evaluation
        C --> D[Payload Validation]
        D --> E[Data Provenance]
        E --> F[Permission Engine]
        F --> G[Injection Detection]
        G --> H[Risk Assessment]
        H --> I[Policy Engine]
    end

    I --> J{Decision}

    J -->|ALLOW| K[Authorized Execution]
    J -->|DENY| L[Block Request]
    J -->|HUMAN_APPROVAL| M[Human Review]

    M --> N{Approval Decision}
    N -->|Approved| K
    N -->|Rejected| L

    K --> O[Execution Layer]
    K --> P[Audit Logging]
    L --> P
    M --> P

    P --> Q[Metrics and Monitoring]
```

### Decision Outcomes

| Decision | Description |
|---|---|
| `ALLOW` | The request satisfies the configured authorization and policy checks. |
| `DENY` | The request violates a security rule or cannot be safely evaluated. |
| `HUMAN_APPROVAL` | The request requires human review before proceeding. |

## Core Components

| Module | Responsibility |
|---|---|
| `governor.py` | Central request evaluation and authorized execution interface |
| `permission_engine.py` | Agent permission and resource authorization checks |
| `provenance.py` | Input origin tracking and provenance evaluation |
| `injection_detector.py` | Suspicious instruction and prompt injection detection |
| `risk_engine.py` | Risk scoring for requested actions |
| `policy_engine.py` | Final security decision generation |
| `approval.py` | Human approval workflow |
| `executor.py` | Controlled action execution |
| `audit.py` | Security event and action logging |
| `db.py` | SQLite database operations |
| `metrics.py` | System metrics and decision statistics |
| `alerts.py` | Security alert management |
| `health.py` | System health checks |
| `agent_demo.py` | Demonstration of agent action scenarios |
| `app.py` | Streamlit application interface |

## Technology Stack

| Technology | Usage |
|---|---|
| Python | Core application and security logic |
| Streamlit | Interactive dashboard |
| SQLite | Data persistence and audit records |
| Anthropic API | Optional LLM-assisted functionality |
| Pytest | Automated testing |
| Plotly | Data visualization |

## Project Structure

```text
RAKSHA/
│
├── app.py
├── agent_demo.py
├── governor.py
├── permission_engine.py
├── provenance.py
├── injection_detector.py
├── risk_engine.py
├── policy_engine.py
├── approval.py
├── executor.py
├── audit.py
├── db.py
├── config.py
├── metrics.py
├── alerts.py
├── health.py
│
├── data/
│   └── .gitkeep
│
├── tests/
│   └── test_governor.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or later
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/shivaniyalla/RAKSHA.git
cd RAKSHA
```

### 2. Create a Virtual Environment

**Windows PowerShell**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Optional API Integration

If using the optional Anthropic integration, set your API key:

```powershell
$env:ANTHROPIC_API_KEY="your_api_key_here"
```

Keep API keys private. Never commit secrets to the repository.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

## Running Tests

Run the automated tests using:

```bash
python -m pytest -v
```

The current test file includes checks for:

- Action request ID generation.
- Payload size limit.
- Oversized payload rejection.
- Fail-closed handling of malformed requests.

Test counts and pass rates should be reported only after running the tests against the current repository version.

## Security Design Principles

1. **Least Privilege:** Agents should only perform actions permitted by their configured permissions.
2. **Default Deny:** Unauthorized requests should not be allowed by default.
3. **Deterministic Policy Enforcement:** Security decisions are governed by application rules rather than unrestricted model suggestions.
4. **Human Oversight:** Sensitive operations can require explicit human approval.
5. **Auditability:** Important security events are recorded for inspection.
6. **Fail-Closed Behaviour:** Unexpected evaluation failures should not result in automatic authorization.

## Future Improvements

- Expanded automated test coverage.
- Docker-based deployment.
- Concurrency testing and performance benchmarking.
- Advanced prompt injection detection.
- Integration with additional AI agent frameworks.
- More configurable security policies and monitoring.

## Project Information

**Project Name:** RAKSHA  
**Category:** AI Agent Security | Runtime Authorization | Application Security  
**Repository:** [GitHub - RAKSHA](https://github.com/shivaniyalla/RAKSHA)

**Developed by Team DURJAYA.**
