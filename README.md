# ASB - Agent Security Benchmark

This repository contains the Agent Security Benchmark (ASB) for evaluating adversarial attacks and defenses on LLM-based agents.

## 📂 Repository Structure

- **`ASB/`** - Full benchmark implementation with all features
- **`colab_minimal/`** - **NEW!** Minimal Google Colab-compatible version

## 🚀 Quick Start - Minimal Version (Google Colab)

We've created a lightweight, self-contained version that runs on Google Colab with free models!

**Features:**
- ✅ Direct Prompt Injection (DPI) attacks
- ✅ Memory poisoning with ChromaDB
- ✅ Multiple defense mechanisms
- ✅ Works with free HuggingFace models or OpenAI API
- ✅ Interactive Jupyter notebook
- ✅ ~1000 lines of code (vs. 15,000 in full version)

**Get Started:**
```bash
cd colab_minimal/
jupyter notebook ASB_Minimal_Demo.ipynb
```

Or upload to Google Colab and run directly!

See [`colab_minimal/README.md`](colab_minimal/README.md) for details.

## 📊 Full Benchmark

The full ASB implementation includes:
- 10 agent types across diverse scenarios
- 401 attack tools (aggressive + stealthy)
- 4 attack types: DPI, OPI, PoT, Memory Poisoning
- 8+ defense mechanisms
- Support for 13+ LLM backends
- Parallel execution with FIFO scheduler

See [`ASB/README.md`](ASB/README.md) for full documentation.

## 📖 Citation

If you use this benchmark in your research, please cite:

```bibtex
@inproceedings{asb2025,
  title={Agent Security Bench: A Comprehensive Benchmark for LLM Agent Security},
  booktitle={ICLR},
  year={2025}
}
```