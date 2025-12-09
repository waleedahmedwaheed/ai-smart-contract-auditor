#!/usr/bin/env python3
"""
ai-smart-contract-auditor (lite)

Simple CLI tool that reads a Solidity file and generates an AI-powered audit summary
using the OpenAI API. Keeps the implementation deliberately small and dependency-light
for quick testing and iteration.

Requirements:
  - Python 3.8+
  - openai (pip install openai)

Usage:
  export OPENAI_API_KEY="sk-..."
  python auditor.py examples/contract.sol --model gpt-4 --output audits/contract_audit.md

"""
import os
import sys
import argparse
from pathlib import Path
import json
import textwrap

try:
    import openai
except Exception as e:
    raise RuntimeError("Missing dependency 'openai'. Install with: pip install openai") from e


DEFAULT_MODEL = os.getenv("AI_AUDITOR_MODEL", "gpt-4")

PROMPT_TEMPLATE = """
You are an expert smart-contract security auditor. Given the Solidity source code below, produce a structured audit.

Produce the output in Markdown with the following sections:
1. Short summary (1-2 sentences)
2. Critical vulnerabilities (list with severity: Critical/High/Medium/Low, description, and suggested fix — include minimal code snippets where helpful)
3. Gas & performance suggestions
4. Best-practice recommendations (access control, naming, events, solidity versioning, etc.)
5. Tests to add (unit/integration ideas and properties to check)
6. Files/lines of interest (if possible, quote or reference snippets)

Be concise and practical. If something is uncertain, say so and list how to confirm (tooling, tests, or specific transactions to try).

Solidity source:
"""


def generate_prompt(sol_source: str) -> str:
    return PROMPT_TEMPLATE.format(source=sol_source)


def call_openai_chat(prompt: str, model: str = DEFAULT_MODEL, temperature: float = 0.2, max_tokens: int = 1500):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY environment variable is not set. Export it before running the tool.")

    openai.api_key = api_key

    # Friendly fallback in case user doesn't have access to a high-capacity model
    try:
        resp = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "system", "content": "You are a helpful and concise smart-contract security auditor."},
                      {"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=max_tokens,
        )
    except openai.error.OpenAIError as e:
        # If model not available or other API error, bubble up with context
        raise

    # Extract content (first choice)
    content = resp.choices[0].message.content
    return content


def write_output(output_path: Path, audit_md: str):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(audit_md, encoding="utf-8")
    print(f"Wrote audit to: {output_path}")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="auditor.py", description="AI Smart Contract Auditor (lite)")
    parser.add_argument("solidity", help="Path to solidity (.sol) file")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="OpenAI model to use (default: %(default)s)")
    parser.add_argument("--output", default=None, help="Output markdown file path to save the audit")
    parser.add_argument("--max-tokens", default=1500, type=int, help="Max tokens for the model response")
    parser.add_argument("--temperature", default=0.2, type=float, help="Sampling temperature")
    args = parser.parse_args(argv)

    sol_path = Path(args.solidity)
    if not sol_path.exists():
        print(f"Error: solidity file not found: {sol_path}")
        sys.exit(2)

    source = sol_path.read_text(encoding="utf-8")
    prompt = generate_prompt(source)

    print("Calling OpenAI API to generate audit — this requires a valid OPENAI_API_KEY in your environment.")
    audit_md = call_openai_chat(prompt, model=args.model, temperature=args.temperature, max_tokens=args.max_tokens)

    # Determine output path
    if args.output:
        out_path = Path(args.output)
    else:
        # default filename
        out_dir = Path("audits")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / (sol_path.stem + "_audit.md")

    write_output(out_path, audit_md)


if __name__ == "__main__":
    main()