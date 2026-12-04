#!/usr/bin/env python3
"""Compare restored evidence_files to each original manifest's ./logs entries."""
from pathlib import Path
import hashlib
root = Path(__file__).resolve().parent
for pkg in sorted((root / 'restored').iterdir()):
    expected = {}
    for line in (pkg / 'UPSTREAM_SHA256SUMS.txt').read_text().splitlines():
        digest, path = line.split('  ', 1)
        if path.startswith('./logs/'):
            expected[path.removeprefix('./logs/')] = digest
    files = {p.name: p for p in (pkg / 'evidence_files').iterdir() if p.is_file()}
    if set(expected) != set(files):
        raise SystemExit(f'{pkg.name}: missing {set(expected)-set(files)}; unexpected {set(files)-set(expected)}')
    for name, digest in expected.items():
        if hashlib.sha256(files[name].read_bytes()).hexdigest() != digest:
            raise SystemExit(f'{pkg.name}: hash mismatch: {name}')
    print(f'{pkg.name}: {len(files)}/{len(expected)} match original manifest')
