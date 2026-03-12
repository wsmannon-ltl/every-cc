#!/usr/bin/env python3
"""
Podcast Description Translator (Chinese → English)
Uses Claude claude-opus-4-6 to translate Chinese podcast descriptions.

Usage:
  # Interactive mode (default)
  python translate.py

  # Translate a single description
  python translate.py "播客描述文字"

  # Translate from a file (one description per line)
  python translate.py --file descriptions.txt

  # Translate from stdin
  echo "播客描述文字" | python translate.py --stdin

  # Output as JSON
  python translate.py --file descriptions.txt --json
"""

import anthropic
import argparse
import json
import sys
from pathlib import Path


SYSTEM_PROMPT = """You are a professional translator specializing in podcast content.
Translate Chinese podcast descriptions into natural, engaging English.
Preserve the tone, style, and key details of the original.
Return only the translated text — no explanations, notes, or extra formatting."""


def translate(client: anthropic.Anthropic, text: str) -> str:
    """Translate a single Chinese text to English."""
    text = text.strip()
    if not text:
        return ""

    response = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": text}],
    )
    return response.content[0].text.strip()


def run_interactive(client: anthropic.Anthropic) -> None:
    """Interactive REPL: paste a description, get translation."""
    print("Chinese → English Podcast Translator")
    print("Paste a description and press Enter. Type 'quit' or Ctrl+C to exit.\n")

    while True:
        try:
            text = input("Chinese description: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if text.lower() in ("quit", "exit", "q"):
            print("Bye!")
            break

        if not text:
            continue

        print("Translating...", end=" ", flush=True)
        result = translate(client, text)
        print(f"\nEnglish: {result}\n")


def run_file(client: anthropic.Anthropic, filepath: str, as_json: bool) -> None:
    """Translate all non-empty lines in a file."""
    lines = Path(filepath).read_text(encoding="utf-8").splitlines()
    descriptions = [l.strip() for l in lines if l.strip()]

    if not descriptions:
        print("No descriptions found in file.", file=sys.stderr)
        sys.exit(1)

    results = []
    for i, desc in enumerate(descriptions, 1):
        print(f"[{i}/{len(descriptions)}] Translating...", file=sys.stderr, end=" ", flush=True)
        translation = translate(client, desc)
        print("done", file=sys.stderr)
        results.append({"original": desc, "english": translation})

    if as_json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for item in results:
            print(f"Original : {item['original']}")
            print(f"English  : {item['english']}")
            print()


def run_stdin(client: anthropic.Anthropic, as_json: bool) -> None:
    """Read from stdin and translate."""
    text = sys.stdin.read().strip()
    if not text:
        print("No input provided.", file=sys.stderr)
        sys.exit(1)

    translation = translate(client, text)
    if as_json:
        print(json.dumps({"original": text, "english": translation}, ensure_ascii=False, indent=2))
    else:
        print(translation)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Translate Chinese podcast descriptions to English using Claude.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("text", nargs="?", help="Chinese text to translate (inline)")
    parser.add_argument("--file", "-f", metavar="PATH", help="File with one description per line")
    parser.add_argument("--stdin", "-s", action="store_true", help="Read input from stdin")
    parser.add_argument("--json", "-j", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env

    if args.stdin:
        run_stdin(client, as_json=args.json)
    elif args.file:
        run_file(client, args.file, as_json=args.json)
    elif args.text:
        result = translate(client, args.text)
        if args.json:
            print(json.dumps({"original": args.text, "english": result}, ensure_ascii=False, indent=2))
        else:
            print(result)
    else:
        run_interactive(client)


if __name__ == "__main__":
    main()
