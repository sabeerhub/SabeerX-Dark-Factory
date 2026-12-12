#!/usr/bin/env python3
"""Check mandate files stay generic (stdlib only).

Flags, with file and line number:
- missing required sections (exact headings)
- endpoint paths, e.g. /v1/things/{id} or /things/list
- HTTP status codes, e.g. HTTP 500, or a 3-digit code followed by "error"
- backtick-quoted field names, e.g. `some_field`
- superlatives (words comparing against everything else)

Usage: python3 check_mandates.py mandates/*.md
Exit 0 = clean, 1 = findings, 2 = usage error.
"""
import re
import sys
from pathlib import Path

REQUIRED = ["## Owns", "## Picks up work", "## Passes work on", "## Says no when"]

SUPERLATIVES = {
    "best", "worst", "fastest", "slowest", "largest", "smallest", "biggest",
    "greatest", "highest", "lowest", "strongest", "weakest", "smartest",
    "cheapest", "easiest", "hardest", "longest", "shortest", "newest",
    "oldest", "finest", "perfect", "flawless", "unbeatable", "ultimate",
    "supreme", "optimal", "maximum", "minimum",
}

ENDPOINT = re.compile(r"(?<![\w.])/(?:v\d+/)?[a-z][a-z0-9_-]*(?:/[a-z0-9_{}.-]+)+", re.I)
HTTP_CODE = re.compile(r"\bHTTP\s*[1-5]\d\d\b|\b[1-5]\d\d\s+error\b", re.I)
FIELD_NAME = re.compile(r"`[a-z][a-z0-9]*_[a-z0-9_]+`")


def check(path: Path) -> list[str]:
    findings = []
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    for heading in REQUIRED:
        if heading not in lines:
            findings.append(f"{path}: missing section '{heading}'")
    for i, line in enumerate(lines, 1):
        if ENDPOINT.search(line):
            findings.append(f"{path}:{i}: endpoint path: {line.strip()}")
        if HTTP_CODE.search(line):
            findings.append(f"{path}:{i}: HTTP status code: {line.strip()}")
        if FIELD_NAME.search(line):
            findings.append(f"{path}:{i}: backtick field name: {line.strip()}")
        for word in re.findall(r"[A-Za-z]+", line):
            if word.lower() in SUPERLATIVES:
                findings.append(f"{path}:{i}: superlative '{word}': {line.strip()}")
    return findings


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    all_findings: list[str] = []
    for name in argv:
        all_findings.extend(check(Path(name)))
    for finding in all_findings:
        print(finding)
    print(f"checked {len(argv)} files, {len(all_findings)} findings")
    return 1 if all_findings else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
