# AegisFlow: Privacy-Sovereign Multi-Agent Architecture via MCP

AegisFlow is a production-grade, local-first multi-agent system designed to process sensitive case files (such as medical records or legal disputes) without exposing Personally Identifiable Information (PII) to external LLM runtimes.

By leveraging the Google Gen AI SDK, declarative multi-agent pipelines, and a decoupled Model Context Protocol (MCP) server layer running over asynchronous standard I/O streams (`stdio`), AegisFlow enforces a strict privacy boundary: raw PII never leaves your machine, and complex policy reasoning is conducted entirely on blinded data structures.

---

## 🧬 Architectural Overview

[Raw Data Entry] ──> (Gemini-2.5-Flash) ──> [Tokenized Data] ──> (Gemini-2.5-Pro) ──> [Blinded Reasoning]
│                                           ▲
└───> [Local Mapping Index] ────────────────┤
(Held strictly in RAM)                └──> (MCP Server: secure_vault)
Fetches Regulatory Codes via JSON-RPC


* **Boundary Sanitization (Data Minimization):** Powered by `gemini-2.5-flash`, the intake pipeline identifies raw PII (Names, SSNs, Case IDs) and maps them to deterministic tokens (`[HIDDEN_ID_xx]`). The lookup index is preserved exclusively within local runtime application memory.
* **Decoupled Context Extraction (MCP Server):** The orchestrator dynamically spawns a standalone host process (`mcp_server/secure_vault.py`) acting as an abstraction layer over local regulatory records, fetching backing compliance codes (e.g., `STATUTE-402-A`) via secure JSON-RPC pipes.
* **Sovereign Analytical Core (Pro Reasoning):** Sanitized text strings combined with target regulations are handed off to `gemini-2.5-pro` to formulate validated structured counters or legal advocacy briefs on a completely blinded dataset.
* **Deterministic Local Reconstitution:** The final output document is safely re-hydrated client-side with original metadata variables right before compilation.

---

## 🚀 Ecosystem Integration & Manifest

AegisFlow natively supports pluggable tool discoverability. The workspace includes an automated configuration manifest located at `src/antigravity.json`. This file registers the decoupled `secure_vault` server context directly into developer desktop environments, translating our specialized client-side compliance capabilities into a reusable, system-wide agentic tool.

---

## 📁 Repository Workspace Directory Layout

```text
aegisflow/
├── .gitignore            # Explicit version control boundary rules
├── requirements.txt      # Strongly typed ecosystem dependencies
├── README.md             # Core architecture documentation
├── mcp_server/
│   ├── __init__.py       # Package marker
│   └── secure_vault.py   # Standard I/O MCP Server exposing host database tools
├── src/
│   ├── __init__.py       # Package marker
│   ├── config.py         # Socket proxy overrides & Google GenAI initialization
│   ├── agent_graph.py    # Multi-agent state machine and runtime pipeline
│   └── antigravity.json  # Native workspace tool integration manifest
└── tests/
    └── eval_suite.py     # Data-leakage verification harness
⚡ Quick Start & Verification
Prerequisites
Ensure your local environment variable for the Google Gen AI API key is configured (this is omitted from source control via .gitignore rules):

Bash
# On Windows (Command Prompt)
set GEMINI_API_KEY=your_api_key_here

# On Linux/macOS
export GEMINI_API_KEY="your_api_key_here"
Installation & Execution
1. Install dependencies:

   Bash
   pip install -r requirements.txt

2. Execute the primary multi-agent orchestration pipeline:

   Bash
   python src/agent_graph.py

3. Run the automated evaluation and leakage validation harness:

   Bash
   python tests/eval_suite.py