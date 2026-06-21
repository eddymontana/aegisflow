 # AegisFlow: Privacy-Sovereign Multi-Agent Architecture via MCP

AegisFlow is a production-grade, local-first multi-agent system designed to process sensitive case files (such as medical records or legal disputes) without exposing Personally Identifiable Information (PII) to external LLM runtimes. 

By leveraging the **Google Gen AI SDK**, declarative multi-agent pipelines, and a decoupled **Model Context Protocol (MCP)** server layer running over asynchronous standard I/O streams (`stdio`), AegisFlow enforces a strict privacy boundary: raw PII never leaves your machine, and complex policy reasoning is conducted entirely on blinded data structures.

---

## 🧬 Architectural Overview

1. **Boundary Sanitization (Data Minimization):** Powered by `gemini-2.5-flash`, the intake pipeline identifies raw PII (Names, SSNs, Case IDs) and maps them to deterministic tokens (`[HIDDEN_ID_xx]`). The lookup index is preserved exclusively within local runtime application memory.
2. **Decoupled Context Extraction (MCP Server):** The orchestrator dynamically spawns a standalone process (`mcp_server/secure_vault.py`) acting as an abstraction layer over local regulatory records, fetching backing compliance codes (e.g., *STATUTE-402-A*) via secure JSON-RPC pipes.
3. **Sovereign Analytical Core (Pro Reasoning):** Sanitized text strings combined with target regulations are handed off to `gemini-2.5-pro` to formulate validated structured counters or legal advocacy briefs on a completely blinded dataset.
4. **Deterministic Local Reconstitution:** The final output document is safely re-hydrated client-side with original metadata variables right before compilation.

---

## 📁 Repository Workspace Directory Layout

```text
aegisflow/
├── .env                  # Environment configurations (API Keys) - [GIT-IGNORED]
├── .gitignore            # Explicit version control boundary rules
├── requirements.txt      # Strongly typed ecosystem dependencies
├── README.md             # Core architecture documentation
├── src/
│   ├── __init__.py       # Package marker
│   ├── config.py         # Socket proxy overrides & Google GenAI initialization
│   └── agent_graph.py    # Multi-agent state machine and runtime pipeline
├── mcp_server/
│   ├── __init__.py       # Package marker
│   └── secure_vault.py   # Standard I/O MCP Server exposing host database tools
└── tests/
    └── eval_suite.py     # Data-leakage verification harness
