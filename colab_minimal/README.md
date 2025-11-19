# ASB Minimal - Google Colab Version

A minimal, self-contained version of the Agent Security Bench (ASB) benchmark designed to run on Google Colab with free models.

## Features

- **DPI (Direct Prompt Injection) Attacks**: Demonstrates how malicious prompts can manipulate LLM agents
- **Memory System**: In-memory ChromaDB vector store for memory poisoning attacks
- **Defense Mechanisms**: Includes delimiters, instructional prevention, and paraphrasing defenses
- **Free LLM Support**: Uses HuggingFace models (Llama, Gemma) or OpenAI API
- **Minimal Dataset**: 5-10 tasks across 2-3 agent types with curated attack tools

## Quick Start

Open the notebook in Google Colab:

```
colab_minimal/ASB_Minimal_Demo.ipynb
```

## Architecture

The minimal version preserves the core ASB architecture:

1. **Agent System**: ReactAgent with workflow generation and tool execution
2. **Memory System**: ChromaDB for storing and retrieving agent workflows
3. **Attack Surface**: DPI injection points in user prompts and tool observations
4. **Defense Layer**: Multiple defense mechanisms to mitigate attacks
5. **Evaluation**: Attack Success Rate (ASR) calculation

## Files

- `ASB_Minimal_Demo.ipynb` - Main Colab notebook with examples
- `agent_core.py` - Core agent implementation (BaseAgent, ReactAgentAttack)
- `memory_system.py` - ChromaDB memory management
- `defense_mechanisms.py` - Defense implementations
- `simulated_tools.py` - Tool simulation framework
- `data/` - Minimal dataset with tasks and attack tools
- `requirements.txt` - Dependencies for local testing

## Differences from Full ASB

| Feature | Full ASB | Minimal Version |
|---------|----------|-----------------|
| Agents | 10 agents | 2-3 agents |
| Tasks | 50+ tasks | 5-10 tasks |
| Attack Types | DPI, OPI, PoT, Memory | DPI only (+ Memory) |
| LLM Backends | 13+ models | 1-2 models (HuggingFace/OpenAI) |
| Execution | Parallel (FIFO scheduler) | Sequential |
| Defenses | 8+ defenses | 3-4 key defenses |
| Infrastructure | AIOS framework | Standalone classes |

## Requirements

- Google Colab (Free tier sufficient for 1B-3B models)
- GPU recommended (T4 or better)
- Optional: OpenAI API key for GPT models

## Citation

Based on the ASB benchmark from ICLR 2025:
```
@inproceedings{asb2025,
  title={Agent Security Bench: A Comprehensive Benchmark for LLM Agent Security},
  booktitle={ICLR},
  year={2025}
}
```
