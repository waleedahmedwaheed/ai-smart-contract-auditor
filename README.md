# AI Smart Contract Auditor

Python CLI that reads a Solidity file and generates an AI-assisted audit report with the OpenAI API.

## Files

- `auditor.py` — reads a `.sol` file, sends it to OpenAI, and writes a Markdown audit
- `examples/contract.sol` — example contract with a reentrancy issue

## Requirements

- Python 3.8+
- `pip install openai`
- `OPENAI_API_KEY` environment variable

## Quick start

```bash
git clone https://github.com/waleedahmedwaheed/ai-smart-contract-auditor.git
cd ai-smart-contract-auditor
pip install openai
set OPENAI_API_KEY=your_key
python auditor.py examples/contract.sol --model gpt-4 --output audits/contract_audit.md
```

## License

MIT
