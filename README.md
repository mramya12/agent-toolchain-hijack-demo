# Agent Toolchain Hijack Demo
This repository contains a minimal reproducible demonstration of LLM agent toolchain hijacking and runtime defense using an Agent Execution Firewall.

The demo shows how reasoning-to-action pipelines can be manipulated without exploiting traditional software vulnerabilities, and how runtime validation can prevent agent-driven attacks.

## Demo Goals

This project demonstrates:
1. Instruction-injection-driven tool misuse
2. Retrieval (RAG) manipulation
3. Agent memory persistence
4. Sensitive file exfiltration via agent tools
5. Runtime policy enforcement using an execution firewall

This is intentionally a small, single-machine demo designed for live presentations and experimentation.

Installation

Clone the repository:
```
git clone \<repo-url\>
cd agent-toolchain-hijack-demo
```

Install dependencies:

`pip install -r requirements.txt`

Start the agent:

`python agent.py`

## Agent Execution Firewall

The firewall demonstrates runtime security controls:
1. Tool invocation validation
2. Command allow-listing
3. Sensitive file protection
4. Audit visibility
5. Policy enforcement before execution

This models a runtime defense layer for autonomous agents.

## Security Disclaimer

This project is for:
1. Security research
2. Defensive experimentation
3. Educational demonstrations

Do not deploy this agent architecture in production systems.
