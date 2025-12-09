# AI Smart Contract Auditor (Lite)

Small example project that demonstrates a Python CLI utility to generate an AI-powered audit
for a Solidity file via the OpenAI API.

## Files
- `auditor.py` — CLI script. Reads a `.sol` file, sends it to OpenAI, writes a Markdown audit.
- `examples/contract.sol` — example vulnerable contract (reentrancy) you can test with.

## Requirements
- Python 3.8+
- `pip install openai`
- An OpenAI API key (set `OPENAI_API_KEY` environment variable)

## Quick start
1. Install dependencies:

```bash
python -m pip install --upgrade pip
pip install openai