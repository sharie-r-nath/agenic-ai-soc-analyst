# Agentic AI SOC Copilot

An Agentic AI-powered Security Operations Center (SOC) Copilot built using LangGraph, Streamlit, Retrieval-Augmented Generation (RAG), and human-in-the-loop security orchestration.

This platform simulates an intelligent SOC workflow where multiple AI agents collaborate to analyze alerts, retrieve relevant SOC playbooks, assess severity, recommend actions, and execute approved remediation steps.

---

## 🚀 Features

- Multi-Agent SOC Workflow using LangGraph
- AI-driven Incident Analysis
- SOC Playbook Retrieval using TF-IDF + RAG
- Human-in-the-loop Approval System
- Automated Action Recommendation Engine
- Incident Report Generation
- Streamlit-based SOC Dashboard
- Stateful Agentic Workflow Orchestration
- Modular Security Agent Architecture

---

## 🧠 Architecture Overview

The system orchestrates multiple SOC-focused AI agents:

1. Alert Parser Agent
2. Playbook Retrieval Agent
3. Incident Analysis Agent
4. Severity Classification Agent
5. Recommendation Agent
6. Human Approval Agent
7. MCP Action Execution Agent
8. Report Generation Agent

The workflow is coordinated using LangGraph state transitions.

---

## 🔄 Agentic SOC Workflow

```text
Raw Alert
   ↓
Alert Parser Agent
   ↓
Playbook RAG Retrieval
   ↓
Incident Analysis
   ↓
Severity Assignment
   ↓
Action Recommendations
   ↓
Human Approval
   ↓
Action Execution
   ↓
Incident Report Generation