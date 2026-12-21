#!/usr/bin/env python3
"""Lint the public skills pack for leaks, prohibited dashes, secrets, and metadata issues.

Generic safety checks live in this public script. Pass any organization-specific
private denylist at runtime via --terms-file or the PRIVATE_TERMS_FILE env var
so private names and identifiers are never committed to a public repository.
"""
import argparse
import os
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {'.git', '__pycache__', '.pytest_cache'}

# Strictly generic checks (no organization-specific private identifiers).
GENERIC_RULES = [
    ('em dash', re.compile('[\u2014]')),
    ('en dash', re.compile('[\u2013]')),
    ('other unicode dash', re.compile('[\u2012\u2015\u2212]')),
    ('zero-width char', re.compile('[\u200b\u200c\u200d\ufeff]')),
    ('local user path', re.compile(r'(/Users/[A-Za-z0-9._-]+|C:\\Users\\[A-Za-z0-9._-]+|(?<![A-Za-z0-9:])/home/[A-Za-z0-9._-]+)', re.I)),
    ('private memory path', re.compile('~/' + 'memory/', re.I)),
    ('secret vault uri', re.compile('op' + '://', re.I)),
    ('api key (sk-)', re.compile(r'sk-[A-Za-z0-9_-]{20,}')),
    ('github token', re.compile(r'(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})')),
    ('slack token', re.compile(r'xox[abprs]-[A-Za-z0-9-]{10,}')),
    ('google api key', re.compile(r'AIza[0-9A-Za-z_-]{30,}')),
    ('aws access key', re.compile(r'AKIA[0-9A-Z]{16}')),
    ('jwt token', re.compile(r'eyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}')),
    ('private key block', re.compile('-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----')),
    ('regulated acronym', re.compile(r'(?<![A-Za-z])(HI' + r'PAA|BA' + r'A|P' + r'HI)(?![A-Za-z])', re.I)),
    ('partner claim', re.compile(r'openai\s+partner', re.I)),
]

NAME_RE = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')


def load_private_terms(terms_file: Path | None) -> list[tuple[str, re.Pattern[str]]]:
    rules: list[tuple[str, re.Pattern[str]]] = []
    if not terms_file:
        return rules
    if not terms_file.exists():
        raise FileNotFoundError(f'Terms file not found: {terms_file}')
    for idx, raw in enumerate(terms_file.read_text(encoding='utf-8').splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('re:'):
            pat = line[3:].strip()
            rules.append((f'private-term:{idx}', re.compile(pat, re.I)))
        elif line.startswith('sub:'):
            term = line[4:].strip()
            rules.append((f'private-term:{idx}', re.compile(re.escape(term), re.I)))
        else:
            rules.append((f'private-term:{idx}', re.compile(r'(?<!\w)' + re.escape(line) + r'(?!\w)', re.I)))
    return rules


def check_frontmatter(path: Path, content: str, relative: Path, hits: list[str]) -> None:
    match = re.match(r'\A---\s*\n(.*?)\n---(?:\s*\n|\s*$)', content, re.S)
    if not match:
        hits.append(f'{relative}:1:missing frontmatter')
        return
    fields = dict(re.findall(r'^(name|description):\s*(.*?)\s*$', match.group(1), re.M))
    name = fields.get('name', '').strip(' "\'')
    desc = fields.get('description', '').strip(' "\'')
    if name != path.parent.name:
        hits.append(f'{relative}:1:frontmatter name mismatch')
    if not NAME_RE.match(name) or len(name) > 64:
        hits.append(f'{relative}:1:invalid skill name format or length (>64)')
    if not desc:
        hits.append(f'{relative}:1:missing frontmatter description')
    elif len(desc) > 1024:
        hits.append(f'{relative}:1:frontmatter description exceeds 1024 chars')


def main() -> int:
    parser = argparse.ArgumentParser(description='Lint public skills pack.')
    parser.add_argument('--terms-file', type=Path, default=None, help='Optional external private denylist file.')
    args = parser.parse_args()

    env_path = os.environ.get('PRIVATE_TERMS_FILE', '').strip()
    terms_file = args.terms_file or (Path(env_path) if env_path else None)
    try:
        private_rules = load_private_terms(terms_file)
    except Exception as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 2

    all_rules = GENERIC_RULES + private_rules
    hits: list[str] = []
    scanned = 0

    skills_dir = ROOT / 'skills'
    if skills_dir.is_dir():
        for entry in sorted(skills_dir.iterdir()):
            if entry.is_dir() and not (entry / 'SKILL.md').is_file():
                hits.append(f'{entry.relative_to(ROOT)}:1:skill folder missing SKILL.md')

    for path in sorted(ROOT.rglob('*')):
        rel = path.relative_to(ROOT)
        if not path.is_file() or any(part in SKIP_DIRS for part in rel.parts):
            continue
        try:
            raw_content = path.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            hits.append(f'{rel}:1:non-utf8 file (inspect binary metadata manually)')
            continue
        scanned += 1
        content = unicodedata.normalize('NFKC', raw_content)
        # Line-by-line check for precise locations.
        for number, line in enumerate(content.splitlines(), 1):
            for label, pattern in all_rules:
                if pattern.search(line):
                    hits.append(f'{rel}:{number}:{label}')
        # Collapsed-whitespace check catches terms split across line breaks.
        collapsed = re.sub(r'\s+', ' ', content)
        for label, pattern in private_rules:
            if pattern.search(collapsed) and not any(h.startswith(f'{rel}:') and h.endswith(f':{label}') for h in hits):
                hits.append(f'{rel}:0:{label} (cross-line)')
        if path.name == 'SKILL.md' and len(rel.parts) == 3 and rel.parts[0] == 'skills':
            check_frontmatter(path, raw_content, rel, hits)

    if hits:
        print('\n'.join(hits))
        return 1
    mode = f'{len(private_rules)} external private rules + ' if private_rules else ''
    print(f'PASS: scanned {scanned} files ({mode}{len(GENERIC_RULES)} generic rules), 0 hits')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
